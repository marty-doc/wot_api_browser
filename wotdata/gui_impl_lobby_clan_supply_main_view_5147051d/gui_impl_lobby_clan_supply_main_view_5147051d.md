# gui.impl.lobby.clan_supply.main_view runtime API

- Module: gui.impl.lobby.clan_supply.main_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:11Z
- Symbols: 249
- Resources: 0

## Runtime symbols

### gui.impl.lobby.clan_supply.main_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "AccountSettings", 
    "ClanSupplyEventLogger", 
    "ClanSupplyLogKeys", 
    "ClanSupplyModel", 
    "ClanSupplyViews", 
    "Currency", 
    "GUI_SETTINGS", 
    "GUI_START_BEHAVIOR", 
    "GuiSettingsBehavior", 
    "IItemsCache", 
    "ISettingsCore", 
    "IWalletController", 
    "MainView", 
    "PresenterLazyLoader", 
    "ProgressionPage", 
    "QuestsPage", 
    "SETTINGS_SECTIONS", 
    "SubModelPresenter", 
    "TabModel", 
    "VIEW_ALIAS", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "_SubModelInfo", 
    "_logger", 
    "args2params", 
    "dependency", 
    "getMainSoundSpace", 
    "logging", 
    "partial", 
    "replaceNoneKwargsModel", 
    "showBrowserOverlayView", 
    "showStrongholds", 
    "typing", 
    "weakref"
  ]
}

### gui.impl.lobby.clan_supply.main_view.AccountSettings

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

### gui.impl.lobby.clan_supply.main_view.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.AccountSettings", 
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

### gui.impl.lobby.clan_supply.main_view.ClanSupplyEventLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_eventParent", 
    "logCloseEvent", 
    "logOpenEvent"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

### gui.impl.lobby.clan_supply.main_view.ClanSupplyEventLogger.logCloseEvent

- Kind: method
- Signature: (self, item, info)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ClanSupplyEventLogger", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "info"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/clan_supply/loggers.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.ClanSupplyEventLogger.logOpenEvent

- Kind: method
- Signature: (self, item, parentScreen)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ClanSupplyEventLogger", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "parentScreen"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/uilogging/clan_supply/loggers.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.ClanSupplyLogKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BACK_BUTTON", 
    "CLAN_LANDING", 
    "HANGAR_HEADER", 
    "NOTIFICATION", 
    "PROGRESSION_SCREEN", 
    "QUESTS_SCREEN", 
    "SIDEBAR_PROGRESSION", 
    "SIDEBAR_QUEST", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.clan_supply.main_view.ClanSupplyModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getCurrencyValue", 
    "getPageViewId", 
    "getProgressionModelType", 
    "getQuestsModelType", 
    "getSidebarType", 
    "onClose", 
    "onInfoPageOpen", 
    "progressionModel", 
    "questsModel", 
    "setCurrencyValue", 
    "setPageViewId", 
    "sidebar"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.clan_supply.main_view.ClanSupplyModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ClanSupplyModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/clan_supply/clan_supply_model.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.ClanSupplyModel.getCurrencyValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ClanSupplyModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/clan_supply/clan_supply_model.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.ClanSupplyModel.getPageViewId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ClanSupplyModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/clan_supply/clan_supply_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.ClanSupplyModel.getProgressionModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ClanSupplyModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/clan_supply/clan_supply_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.ClanSupplyModel.getQuestsModelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ClanSupplyModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/clan_supply/clan_supply_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.ClanSupplyModel.getSidebarType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ClanSupplyModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/clan_supply/clan_supply_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.ClanSupplyModel.progressionModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ClanSupplyModel"
}

### gui.impl.lobby.clan_supply.main_view.ClanSupplyModel.questsModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ClanSupplyModel"
}

### gui.impl.lobby.clan_supply.main_view.ClanSupplyModel.setCurrencyValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ClanSupplyModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/clan_supply/clan_supply_model.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.ClanSupplyModel.setPageViewId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ClanSupplyModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/clan_supply/clan_supply_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.ClanSupplyModel.sidebar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ClanSupplyModel"
}

### gui.impl.lobby.clan_supply.main_view.ClanSupplyViews

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "PROGRESSION", 
    "QUESTS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.lobby.clan_supply.main_view.Currency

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

### gui.impl.lobby.clan_supply.main_view.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.Currency", 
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

### gui.impl.lobby.clan_supply.main_view.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.Currency", 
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

### gui.impl.lobby.clan_supply.main_view.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.Currency", 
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

### gui.impl.lobby.clan_supply.main_view.GUI_SETTINGS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.impl.lobby.clan_supply.main_view.GUI_START_BEHAVIOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.clan_supply.main_view.GuiSettingsBehavior

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BIRTHDAY_CALENDAR_INTRO_SHOWED", 
    "CLAN_SUPPLY_INTRO_SHOWN", 
    "COMP7_YEARLY_ANIMATION_SEEN", 
    "CREW_MENTORING_LICENSE_AWARDS_SHOWN", 
    "CREW_PE_WELCOME_SHOWN", 
    "DISPLAY_PLATOON_MEMBER_CLICKED", 
    "FREE_XP_INFO_DIALOG_SHOWED", 
    "IS_PRESTIGE_ONBOARDING_VIEWED", 
    "PRESTIGE_FIRST_ENTRY_NOTIFICATION_SHOWN", 
    "RANKED_WELCOME_VIEW_SHOWED", 
    "RANKED_WELCOME_VIEW_STARTED", 
    "VEH_POST_PROGRESSION_UNLOCK_MSG_NEED_SHOW", 
    "W2GT_APPLIED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.clan_supply.main_view.IItemsCache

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

### gui.impl.lobby.clan_supply.main_view.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.IItemsCache"
}

### gui.impl.lobby.clan_supply.main_view.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.IItemsCache", 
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

### gui.impl.lobby.clan_supply.main_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.IItemsCache", 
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

### gui.impl.lobby.clan_supply.main_view.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.IItemsCache"
}

### gui.impl.lobby.clan_supply.main_view.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.IItemsCache", 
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

### gui.impl.lobby.clan_supply.main_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.IItemsCache", 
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

### gui.impl.lobby.clan_supply.main_view.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.IItemsCache"
}

### gui.impl.lobby.clan_supply.main_view.ISettingsCore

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

### gui.impl.lobby.clan_supply.main_view.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ISettingsCore", 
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

### gui.impl.lobby.clan_supply.main_view.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ISettingsCore", 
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

### gui.impl.lobby.clan_supply.main_view.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ISettingsCore", 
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

### gui.impl.lobby.clan_supply.main_view.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ISettingsCore", 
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

### gui.impl.lobby.clan_supply.main_view.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ISettingsCore", 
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

### gui.impl.lobby.clan_supply.main_view.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ISettingsCore", 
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

### gui.impl.lobby.clan_supply.main_view.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ISettingsCore", 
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

### gui.impl.lobby.clan_supply.main_view.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ISettingsCore", 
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

### gui.impl.lobby.clan_supply.main_view.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ISettingsCore", 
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

### gui.impl.lobby.clan_supply.main_view.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ISettingsCore", 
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

### gui.impl.lobby.clan_supply.main_view.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ISettingsCore"
}

### gui.impl.lobby.clan_supply.main_view.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ISettingsCore"
}

### gui.impl.lobby.clan_supply.main_view.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ISettingsCore", 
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

### gui.impl.lobby.clan_supply.main_view.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ISettingsCore"
}

### gui.impl.lobby.clan_supply.main_view.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ISettingsCore", 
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

### gui.impl.lobby.clan_supply.main_view.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ISettingsCore", 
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

### gui.impl.lobby.clan_supply.main_view.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ISettingsCore", 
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

### gui.impl.lobby.clan_supply.main_view.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ISettingsCore"
}

### gui.impl.lobby.clan_supply.main_view.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ISettingsCore", 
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

### gui.impl.lobby.clan_supply.main_view.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ISettingsCore"
}

### gui.impl.lobby.clan_supply.main_view.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ISettingsCore", 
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

### gui.impl.lobby.clan_supply.main_view.IWalletController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "componentsStatuses", 
    "isAvailable", 
    "isNotAvailable", 
    "isSyncing", 
    "onWalletStatusChanged", 
    "status"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.clan_supply.main_view.IWalletController.componentsStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.IWalletController"
}

### gui.impl.lobby.clan_supply.main_view.IWalletController.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.IWalletController"
}

### gui.impl.lobby.clan_supply.main_view.IWalletController.isNotAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.IWalletController"
}

### gui.impl.lobby.clan_supply.main_view.IWalletController.isSyncing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.IWalletController"
}

### gui.impl.lobby.clan_supply.main_view.IWalletController.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.IWalletController"
}

### gui.impl.lobby.clan_supply.main_view.MainView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_MainView__clearPages", 
    "_MainView__currentPage", 
    "_MainView__initPages", 
    "_MainView__isClosingBySelf", 
    "_MainView__itemsCache", 
    "_MainView__onClose", 
    "_MainView__onInfoPageOpen", 
    "_MainView__onSideBarTabChanged", 
    "_MainView__openInfoPage", 
    "_MainView__presenterLoader", 
    "_MainView__settingsCore", 
    "_MainView__tabID2ScreenEventLog", 
    "_MainView__tabID2SidebarLog", 
    "_MainView__tabId", 
    "_MainView__tryShowInfoPage", 
    "_MainView__uiLogger", 
    "_MainView__updateBalance", 
    "_MainView__updateTabs", 
    "_MainView__wallet", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_initialize", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent", 
    "switchPage", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.clan_supply.main_view.MainView._MainView__clearPages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.MainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/main_view.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.MainView._MainView__currentPage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.MainView"
}

### gui.impl.lobby.clan_supply.main_view.MainView._MainView__initPages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.MainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/main_view.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.MainView._MainView__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.MainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/main_view.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.MainView._MainView__onInfoPageOpen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.MainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/main_view.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.MainView._MainView__onSideBarTabChanged

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.MainView", 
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

### gui.impl.lobby.clan_supply.main_view.MainView._MainView__openInfoPage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.MainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/main_view.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.MainView._MainView__tryShowInfoPage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.MainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/main_view.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.MainView._MainView__updateBalance

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.MainView", 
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

### gui.impl.lobby.clan_supply.main_view.MainView._MainView__updateTabs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.MainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/main_view.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.MainView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.MainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/main_view.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.MainView._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.MainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/main_view.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.MainView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.MainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/main_view.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.MainView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.MainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/main_view.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.clan_supply.main_view.MainView._onLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.MainView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tabId", 
      "parentScreenLog"
    ], 
    "code_flags": 79, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/main_view.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.clan_supply.main_view.MainView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.MainView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/main_view.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.MainView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.MainView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/main_view.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.MainView.switchPage

- Kind: method
- Signature: (self, tabId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.MainView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabId"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/main_view.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.clan_supply.main_view.MainView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.MainView"
}

### gui.impl.lobby.clan_supply.main_view.PresenterLazyLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_PresenterLazyLoader__loadProgression", 
    "_PresenterLazyLoader__loadQuests", 
    "_PresenterLazyLoader__makeSubModel", 
    "_PresenterLazyLoader__tryToLoadPresenter", 
    "clear"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.clan_supply.main_view.PresenterLazyLoader._PresenterLazyLoader__loadProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.PresenterLazyLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/main_view.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.PresenterLazyLoader._PresenterLazyLoader__loadQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.PresenterLazyLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/main_view.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.PresenterLazyLoader._PresenterLazyLoader__makeSubModel

- Kind: method
- Signature: (viewAlias, loader)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.PresenterLazyLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "viewAlias", 
      "loader"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/main_view.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.PresenterLazyLoader._PresenterLazyLoader__tryToLoadPresenter

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.PresenterLazyLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/main_view.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.PresenterLazyLoader.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.PresenterLazyLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/main_view.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.ProgressionPage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "_ProgressionPage__c11nService", 
    "_ProgressionPage__cachedProgressData", 
    "_ProgressionPage__cachedSettingsData", 
    "_ProgressionPage__checkProgressionIsCompleted", 
    "_ProgressionPage__fillStageModel", 
    "_ProgressionPage__fillVehicleModel", 
    "_ProgressionPage__findInitialSelectedStage", 
    "_ProgressionPage__findStyleRewardID", 
    "_ProgressionPage__findVehicleRewardIntCD", 
    "_ProgressionPage__isFindSelectedStageNeeded", 
    "_ProgressionPage__isMainRewardAvailable", 
    "_ProgressionPage__itemsCache", 
    "_ProgressionPage__onBuyStage", 
    "_ProgressionPage__onDataFailed", 
    "_ProgressionPage__onDataReceived", 
    "_ProgressionPage__onPreviewClick", 
    "_ProgressionPage__onRefresh", 
    "_ProgressionPage__onSelectStage", 
    "_ProgressionPage__onStageInfoRefresh", 
    "_ProgressionPage__rewardStyleID", 
    "_ProgressionPage__rewardVehicleIntCD", 
    "_ProgressionPage__selectedStageID", 
    "_ProgressionPage__tooltips", 
    "_ProgressionPage__updateBalance", 
    "_ProgressionPage__updateProgression", 
    "_ProgressionPage__updateStageInfo", 
    "_ProgressionPage__updateState", 
    "_ProgressionPage__validateRewards", 
    "_ProgressionPage__webController", 
    "_getCallbacks", 
    "_getEvents", 
    "createToolTip", 
    "getTooltipData", 
    "initialize", 
    "viewModel"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

### gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__checkProgressionIsCompleted

- Kind: method
- Signature: (progressData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "progressData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/pages/progression_page.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__fillStageModel

- Kind: method
- Signature: (stageID, stageSettings, stageProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "stageID", 
      "stageSettings", 
      "stageProgress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/pages/progression_page.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__fillVehicleModel

- Kind: method
- Signature: (vehicleModel, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleModel", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/pages/progression_page.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__findInitialSelectedStage

- Kind: method
- Signature: (progressData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "progressData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/pages/progression_page.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__findStyleRewardID

- Kind: method
- Signature: (pointSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "pointSettings"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/pages/progression_page.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__findVehicleRewardIntCD

- Kind: method
- Signature: (pointSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "pointSettings"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/pages/progression_page.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__isMainRewardAvailable

- Kind: method
- Signature: (settingsData, progressData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "settingsData", 
      "progressData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/pages/progression_page.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__onBuyStage

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage", 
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

### gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__onDataFailed

- Kind: method
- Signature: (self, dataName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/pages/progression_page.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__onDataReceived

- Kind: method
- Signature: (self, dataName, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dataName", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/pages/progression_page.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__onPreviewClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/pages/progression_page.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__onRefresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/pages/progression_page.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__onSelectStage

- Kind: method
- Signature: (self, kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "kwargs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/pages/progression_page.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__onStageInfoRefresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/pages/progression_page.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__updateBalance

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage", 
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

### gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__updateProgression

- Kind: method
- Signature: (self, settingsData, progressData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "settingsData", 
      "progressData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/pages/progression_page.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__updateStageInfo

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage", 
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

### gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__updateState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/pages/progression_page.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__validateRewards

- Kind: method
- Signature: (self, rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rewards"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/pages/progression_page.py", 
    "first_line": 364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.ProgressionPage._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/pages/progression_page.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.ProgressionPage._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/pages/progression_page.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.ProgressionPage.createToolTip

- Kind: method
- Signature: (self, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage", 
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

### gui.impl.lobby.clan_supply.main_view.ProgressionPage.getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/pages/progression_page.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.ProgressionPage.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/pages/progression_page.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.clan_supply.main_view.ProgressionPage.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ProgressionPage"
}

### gui.impl.lobby.clan_supply.main_view.QuestsPage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_QuestsPage__cachedQuestData", 
    "_QuestsPage__fillQuestModel", 
    "_QuestsPage__getConditionParams", 
    "_QuestsPage__getQuestSquadState", 
    "_QuestsPage__isPreviousRewardsEmpty", 
    "_QuestsPage__notificationCtrl", 
    "_QuestsPage__notifier", 
    "_QuestsPage__onClaimReward", 
    "_QuestsPage__onDataFailed", 
    "_QuestsPage__onDataReceived", 
    "_QuestsPage__onGoToClans", 
    "_QuestsPage__onRefresh", 
    "_QuestsPage__restartNotifier", 
    "_QuestsPage__tooltips", 
    "_QuestsPage__updateClanInfo", 
    "_QuestsPage__updateQuests", 
    "_QuestsPage__updateState", 
    "_QuestsPage__webController", 
    "_getCallbacks", 
    "_getEvents", 
    "createToolTip", 
    "finalize", 
    "getTooltipData", 
    "initialize", 
    "viewModel"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

### gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__fillQuestModel

- Kind: method
- Signature: (self, questData, prevQuestData, screenStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.QuestsPage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "questData", 
      "prevQuestData", 
      "screenStatus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/pages/quests_page.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__getConditionParams

- Kind: method
- Signature: (rules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.QuestsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rules"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/pages/quests_page.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__getQuestSquadState

- Kind: method
- Signature: (conditionData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.QuestsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "conditionData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/pages/quests_page.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__isPreviousRewardsEmpty

- Kind: method
- Signature: (rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.QuestsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rewards"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/pages/quests_page.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__onClaimReward

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.QuestsPage", 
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

### gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__onDataFailed

- Kind: method
- Signature: (self, dataName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.QuestsPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/pages/quests_page.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__onDataReceived

- Kind: method
- Signature: (self, dataName, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.QuestsPage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dataName", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/pages/quests_page.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__onGoToClans

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.QuestsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/pages/quests_page.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__onRefresh

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.QuestsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/pages/quests_page.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__restartNotifier

- Kind: method
- Signature: (self, timeUntilUpdateState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.QuestsPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "timeUntilUpdateState"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/pages/quests_page.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__updateClanInfo

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.QuestsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/pages/quests_page.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__updateQuests

- Kind: method
- Signature: (self, questsInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.QuestsPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questsInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/pages/quests_page.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__updateState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.QuestsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/pages/quests_page.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.QuestsPage._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.QuestsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/pages/quests_page.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.QuestsPage._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.QuestsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/pages/quests_page.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.QuestsPage.createToolTip

- Kind: method
- Signature: (self, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.QuestsPage", 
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

### gui.impl.lobby.clan_supply.main_view.QuestsPage.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.QuestsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/pages/quests_page.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.QuestsPage.getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.QuestsPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/pages/quests_page.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.QuestsPage.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.QuestsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/clan_supply/pages/quests_page.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.clan_supply.main_view.QuestsPage.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.QuestsPage"
}

### gui.impl.lobby.clan_supply.main_view.SETTINGS_SECTIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 75, 
  "attribute_names": [
    "ADVANCED_ACHIEVEMENTS_STORAGE", 
    "AIM_1", 
    "AIM_2", 
    "AIM_3", 
    "AIM_4", 
    "BATTLEPASS_CAROUSEL_FILTER_1", 
    "BATTLE_BORDER_MAP", 
    "BATTLE_COMM", 
    "BATTLE_EVENTS", 
    "BATTLE_HUD", 
    "BATTLE_MATTERS_QUESTS", 
    "BATTLE_PASS_STORAGE", 
    "CAROUSEL_FILTER_1", 
    "CAROUSEL_FILTER_2", 
    "CAROUSEL_FILTER_3", 
    "CAROUSEL_FILTER_3_GROUP", 
    "COMP7_CAROUSEL_FILTER_1", 
    "COMP7_CAROUSEL_FILTER_2", 
    "COMP7_CAROUSEL_FILTER_3", 
    "COMP7_LIGHT_CAROUSEL_FILTER_1", 
    "COMP7_LIGHT_CAROUSEL_FILTER_2", 
    "COMP7_LIGHT_CAROUSEL_FILTER_3", 
    "CONTACTS", 
    "CONTOUR", 
    "CONTROLS", 
    "DAMAGE_INDICATOR", 
    "DAMAGE_LOG", 
    "DOG_TAGS", 
    "EPICBATTLE_CAROUSEL_FILTER_1", 
    "EPICBATTLE_CAROUSEL_FILTER_2", 
    "EPICBATTLE_CAROUSEL_FILTER_3", 
    "EULA_VERSION", 
    "FALLOUT", 
    "FEEDBACK", 
    "FUN_RANDOM_CAROUSEL_FILTER_1", 
    "FUN_RANDOM_CAROUSEL_FILTER_2", 
    "FUN_RANDOM_CAROUSEL_FILTER_3", 
    "GAME", 
    "GAMEPLAY", 
    "GAME_EXTENDED", 
    "GAME_EXTENDED_2", 
    "GRAPHICS", 
    "GUI_START_BEHAVIOR", 
    "HOLIDAY_OPS", 
    "LIMITED_UI_1", 
    "LIMITED_UI_2", 
    "LIMITED_UI_PERMANENT_1", 
    "LIMITED_UI_PERMANENT_2", 
    "MAPBOX_CAROUSEL_FILTER_1", 
    "MAPBOX_CAROUSEL_FILTER_2", 
    "MAPBOX_CAROUSEL_FILTER_3", 
    "MARKERS", 
    "MARKS_ON_GUN", 
    "ONCE_ONLY_HINTS", 
    "ONCE_ONLY_HINTS_2", 
    "ONCE_ONLY_HINTS_3", 
    "ONCE_ONLY_HINTS_GROUP", 
    "PERSONAL_MISSION_3", 
    "PERSONAL_MISSION_4", 
    "QUESTS_PROGRESS", 
    "RANKED_CAROUSEL_FILTER_1", 
    "RANKED_CAROUSEL_FILTER_2", 
    "RANKED_CAROUSEL_FILTER_3", 
    "REFERRAL_PROGRAM", 
    "ROYALE_CAROUSEL_FILTER_1", 
    "ROYALE_CAROUSEL_FILTER_2", 
    "SENIORITY_AWARDS_STORAGE", 
    "SESSION_STATS", 
    "SITUATIONAL_PERKS", 
    "SOUND", 
    "SPG_AIM", 
    "UI_STORAGE", 
    "UI_STORAGE_2", 
    "UI_STORAGE_GROUP", 
    "UNIT_FILTER"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.clan_supply.main_view.SubModelPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_SubModelPresenter__isLoaded", 
    "_SubModelPresenter__parentView", 
    "_SubModelPresenter__viewModel", 
    "clear", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "getParentWindow", 
    "getViewModel", 
    "initialize", 
    "isLoaded", 
    "parentView"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

### gui.impl.lobby.clan_supply.main_view.SubModelPresenter.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.SubModelPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.SubModelPresenter.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.SubModelPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.SubModelPresenter.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.SubModelPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.SubModelPresenter.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.SubModelPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.SubModelPresenter.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.SubModelPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.SubModelPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.SubModelPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.SubModelPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.SubModelPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.SubModelPresenter.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.SubModelPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.SubModelPresenter.getParentWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.SubModelPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.SubModelPresenter.getViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.SubModelPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.SubModelPresenter.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.SubModelPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/submodel_presenter.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.clan_supply.main_view.SubModelPresenter.isLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.SubModelPresenter"
}

### gui.impl.lobby.clan_supply.main_view.SubModelPresenter.parentView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.SubModelPresenter"
}

### gui.impl.lobby.clan_supply.main_view.TabModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getHasNotification", 
    "getId", 
    "setHasNotification", 
    "setId"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.clan_supply.main_view.TabModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.TabModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/clan_supply/tab_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.TabModel.getHasNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.TabModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/clan_supply/tab_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.TabModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.TabModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/clan_supply/tab_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.TabModel.setHasNotification

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.TabModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/clan_supply/tab_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.TabModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.TabModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/clan_supply/tab_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 232, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### gui.impl.lobby.clan_supply.main_view.ViewFlags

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

### gui.impl.lobby.clan_supply.main_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ViewFlags", 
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

### gui.impl.lobby.clan_supply.main_view.ViewImpl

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

### gui.impl.lobby.clan_supply.main_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ViewImpl", 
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

### gui.impl.lobby.clan_supply.main_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ViewImpl", 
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

### gui.impl.lobby.clan_supply.main_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ViewImpl", 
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

### gui.impl.lobby.clan_supply.main_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ViewImpl", 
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

### gui.impl.lobby.clan_supply.main_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ViewImpl", 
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

### gui.impl.lobby.clan_supply.main_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ViewImpl", 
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

### gui.impl.lobby.clan_supply.main_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ViewImpl", 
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

### gui.impl.lobby.clan_supply.main_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ViewImpl", 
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

### gui.impl.lobby.clan_supply.main_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ViewImpl", 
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

### gui.impl.lobby.clan_supply.main_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ViewImpl", 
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

### gui.impl.lobby.clan_supply.main_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ViewImpl", 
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

### gui.impl.lobby.clan_supply.main_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ViewImpl", 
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

### gui.impl.lobby.clan_supply.main_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ViewImpl", 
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

### gui.impl.lobby.clan_supply.main_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ViewImpl", 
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

### gui.impl.lobby.clan_supply.main_view.ViewSettings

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

### gui.impl.lobby.clan_supply.main_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ViewSettings", 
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

### gui.impl.lobby.clan_supply.main_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ViewSettings"
}

### gui.impl.lobby.clan_supply.main_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ViewSettings"
}

### gui.impl.lobby.clan_supply.main_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ViewSettings"
}

### gui.impl.lobby.clan_supply.main_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ViewSettings"
}

### gui.impl.lobby.clan_supply.main_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view.ViewSettings"
}

### gui.impl.lobby.clan_supply.main_view._SubModelInfo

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

### gui.impl.lobby.clan_supply.main_view._SubModelInfo.ID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view._SubModelInfo"
}

### gui.impl.lobby.clan_supply.main_view._SubModelInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view._SubModelInfo", 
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

### gui.impl.lobby.clan_supply.main_view._SubModelInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _SubModelInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view._SubModelInfo", 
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

### gui.impl.lobby.clan_supply.main_view._SubModelInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _SubModelInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.clan_supply.main_view._SubModelInfo", 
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

### gui.impl.lobby.clan_supply.main_view._SubModelInfo.presenter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.clan_supply.main_view._SubModelInfo"
}

### gui.impl.lobby.clan_supply.main_view._logger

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

### gui.impl.lobby.clan_supply.main_view.args2params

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

### gui.impl.lobby.clan_supply.main_view.getMainSoundSpace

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
    "filename": "scripts/client/gui/impl/lobby/clan_supply/sound_helper.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.clan_supply.main_view.partial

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

### gui.impl.lobby.clan_supply.main_view.replaceNoneKwargsModel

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

### gui.impl.lobby.clan_supply.main_view.showBrowserOverlayView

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
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.clan_supply.main_view.showStrongholds

- Kind: function
- Signature: (url=, reloadView=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "url", 
      "reloadView"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 626, 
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

- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view.ClanSupplyEventLogger — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ClanSupplyEventLogger.logCloseEvent (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ClanSupplyEventLogger — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ClanSupplyEventLogger.logOpenEvent (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ClanSupplyEventLogger — INHERITS → uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view.ClanSupplyLogKeys — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view.ClanSupplyModel — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ClanSupplyModel._initialize (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ClanSupplyModel — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ClanSupplyModel.getCurrencyValue (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ClanSupplyModel — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ClanSupplyModel.getPageViewId (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ClanSupplyModel — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ClanSupplyModel.getProgressionModelType (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ClanSupplyModel — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ClanSupplyModel.getQuestsModelType (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ClanSupplyModel — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ClanSupplyModel.getSidebarType (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ClanSupplyModel — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ClanSupplyModel.setCurrencyValue (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ClanSupplyModel — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ClanSupplyModel.setPageViewId (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ClanSupplyModel — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.main_view.ClanSupplyModel.progressionModel (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.ClanSupplyModel — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.main_view.ClanSupplyModel.questsModel (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.ClanSupplyModel — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.main_view.ClanSupplyModel.sidebar (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.ClanSupplyModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view.ClanSupplyViews — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view.Currency — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.Currency — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.Currency — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view.GuiSettingsBehavior — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.main_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.main_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.main_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ISettingsCore.applySetting (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ISettingsCore.applySettings (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ISettingsCore.clear (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ISettingsCore.fini (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ISettingsCore.getSetting (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ISettingsCore.init (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ISettingsCore.packSettings (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.main_view.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.main_view.ISettingsCore.isReady (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.main_view.ISettingsCore.options (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.main_view.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.main_view.ISettingsCore.storages (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.main_view.IWalletController.componentsStatuses (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.main_view.IWalletController.isAvailable (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.main_view.IWalletController.isNotAvailable (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.main_view.IWalletController.isSyncing (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.main_view.IWalletController.status (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.IWalletController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view.MainView — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.MainView._MainView__clearPages (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.MainView — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.MainView._MainView__initPages (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.MainView — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.MainView._MainView__onClose (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.MainView — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.MainView._MainView__onInfoPageOpen (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.MainView — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.MainView._MainView__onSideBarTabChanged (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.MainView — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.MainView._MainView__openInfoPage (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.MainView — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.MainView._MainView__tryShowInfoPage (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.MainView — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.MainView._MainView__updateBalance (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.MainView — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.MainView._MainView__updateTabs (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.MainView — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.MainView._finalize (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.MainView — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.MainView._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.MainView — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.MainView._getEvents (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.MainView — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.MainView._initialize (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.MainView — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.MainView._onLoading (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.MainView — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.MainView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.MainView — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.MainView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.MainView — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.MainView.switchPage (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.MainView — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.main_view.MainView._MainView__currentPage (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.MainView — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.main_view.MainView.viewModel (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.MainView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view.PresenterLazyLoader — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.PresenterLazyLoader._PresenterLazyLoader__loadProgression (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.PresenterLazyLoader — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.PresenterLazyLoader._PresenterLazyLoader__loadQuests (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.PresenterLazyLoader — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.PresenterLazyLoader._PresenterLazyLoader__makeSubModel (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.PresenterLazyLoader — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.PresenterLazyLoader._PresenterLazyLoader__tryToLoadPresenter (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.PresenterLazyLoader — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.PresenterLazyLoader.clear (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.PresenterLazyLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__checkProgressionIsCompleted (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__fillStageModel (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__fillVehicleModel (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__findInitialSelectedStage (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__findStyleRewardID (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__findVehicleRewardIntCD (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__isMainRewardAvailable (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__onBuyStage (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__onDataFailed (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__onDataReceived (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__onPreviewClick (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__onRefresh (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__onSelectStage (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__onStageInfoRefresh (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__updateBalance (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__updateProgression (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__updateStageInfo (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__updateState (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ProgressionPage._ProgressionPage__validateRewards (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ProgressionPage._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ProgressionPage._getEvents (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ProgressionPage.createToolTip (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ProgressionPage.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ProgressionPage.initialize (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.main_view.ProgressionPage.viewModel (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.ProgressionPage — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view.QuestsPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__fillQuestModel (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.QuestsPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__getConditionParams (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.QuestsPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__getQuestSquadState (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.QuestsPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__isPreviousRewardsEmpty (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.QuestsPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__onClaimReward (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.QuestsPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__onDataFailed (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.QuestsPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__onDataReceived (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.QuestsPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__onGoToClans (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.QuestsPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__onRefresh (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.QuestsPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__restartNotifier (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.QuestsPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__updateClanInfo (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.QuestsPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__updateQuests (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.QuestsPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.QuestsPage._QuestsPage__updateState (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.QuestsPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.QuestsPage._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.QuestsPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.QuestsPage._getEvents (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.QuestsPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.QuestsPage.createToolTip (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.QuestsPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.QuestsPage.finalize (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.QuestsPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.QuestsPage.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.QuestsPage — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.QuestsPage.initialize (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.QuestsPage — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.main_view.QuestsPage.viewModel (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.QuestsPage — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view.SETTINGS_SECTIONS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.SubModelPresenter.clear (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.SubModelPresenter.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.SubModelPresenter.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.SubModelPresenter.createPopOver (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.SubModelPresenter.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.SubModelPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.SubModelPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.SubModelPresenter.finalize (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.SubModelPresenter.getParentWindow (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.SubModelPresenter.getViewModel (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.SubModelPresenter — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.SubModelPresenter.initialize (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.SubModelPresenter — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.main_view.SubModelPresenter.isLoaded (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.SubModelPresenter — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.main_view.SubModelPresenter.parentView (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.SubModelPresenter — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view.TabModel — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.TabModel._initialize (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.TabModel — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.TabModel.getHasNotification (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.TabModel — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.TabModel.getId (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.TabModel — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.TabModel.setHasNotification (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.TabModel — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.TabModel.setId (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.TabModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view.ViewFlags — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.main_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.main_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.main_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.main_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.main_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view._SubModelInfo — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view._SubModelInfo._asdict (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view._SubModelInfo — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view._SubModelInfo._make (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view._SubModelInfo — DECLARES_METHOD → gui.impl.lobby.clan_supply.main_view._SubModelInfo._replace (Runtime class dictionary)
- gui.impl.lobby.clan_supply.main_view._SubModelInfo — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.main_view._SubModelInfo.ID (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view._SubModelInfo — DECLARES_PROPERTY → gui.impl.lobby.clan_supply.main_view._SubModelInfo.presenter (Runtime property descriptor)
- gui.impl.lobby.clan_supply.main_view._SubModelInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.clan_supply.main_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.clan_supply.main_view — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.impl.lobby.clan_supply.main_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.clan_supply.main_view — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.clan_supply.main_view — IMPORTS → typing (Runtime module namespace reference)
- gui.impl.lobby.clan_supply.main_view — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:19:11Z | runtime_introspection | Read-only REPL inventory: 249 symbols and 248 relationships.
