# holiday_ops.gui.impl.lobby.ho_menu_component runtime API

- Module: holiday_ops.gui.impl.lobby.ho_menu_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:55:05Z
- Symbols: 390
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby.ho_menu_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "AccountSettings", 
    "BaseStateObserver", 
    "CelebrityQuestTokenParts", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "HOMainMenu", 
    "HOMainTabsController", 
    "HOWidgetTopMenu", 
    "HoMainMenuModel", 
    "HolidayOps", 
    "HolidayOpsAtmospherePresenter", 
    "HolidayOpsNavigation", 
    "HolidayOpsSoundConfigKeys", 
    "HolidayOpsSoundEvents", 
    "HolidayOpsSoundStates", 
    "HolidayOpsSoundVars", 
    "HolidayOpsSoundsManager", 
    "HolidayOpsState", 
    "ICelebritySceneController", 
    "IFriendServiceController", 
    "IGuiLoader", 
    "IHolidayOpsController", 
    "IHolidayOpsTriggerHintsController", 
    "IItemsCache", 
    "LevelUpAnimation", 
    "MenuTriggerHints", 
    "NyMenuGiftTooltip", 
    "R", 
    "TriggerHintsStates", 
    "TypeView", 
    "ViewComponent", 
    "WidgetFriendStatusHelper", 
    "WidgetLevelProgressHelper", 
    "_MainViewStateObserver", 
    "_SOUNDS_MAP", 
    "_TRIGGER_HINT_TYPES", 
    "absolute_import", 
    "dependency", 
    "fillStringsArray", 
    "getHOGeneralConfig", 
    "getLobbyStateMachine", 
    "getMainMenuName", 
    "showHOHangarNameSelectionWindow", 
    "typing"
  ]
}

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings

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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.BaseStateObserver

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

### holiday_ops.gui.impl.lobby.ho_menu_component.BaseStateObserver.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.BaseStateObserver", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.BaseStateObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.BaseStateObserver", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.BaseStateObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.BaseStateObserver", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.BaseStateObserver.onExitState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.BaseStateObserver", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.BaseStateObserver.onStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.BaseStateObserver", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "COMMANDER", 
    "DAY", 
    "DECAL", 
    "DIGIT_SEPARATOR", 
    "FULL_REWARD", 
    "FULL_SEAL", 
    "FULL_SEAL_TOKEN", 
    "INSCRIPTION", 
    "MARATHON_MASTERY_PREFIX", 
    "MARATHON_PREFIX", 
    "PREFIX", 
    "QUEST", 
    "QUEST_IDS", 
    "QUEST_TYPES", 
    "REROLL", 
    "REROLL_TOKEN", 
    "REWARD", 
    "REWARDS", 
    "SEAL", 
    "SEAL_TOKEN", 
    "SEPARATOR", 
    "STYLE", 
    "TYPE", 
    "_CelebrityQuestTokenParts__splitQuestID", 
    "getFullQuestIDSortKey", 
    "getFullQuestInfo", 
    "getFullQuestOrderInfo", 
    "getTypeFromFullQuestID", 
    "isBattleQuestID", 
    "isCelebrityFullQuestID", 
    "isDayQuestID", 
    "isRerollQuestsID", 
    "isRewardQuestID", 
    "makeQuestID", 
    "makeQuestIDFromDigits", 
    "makeQuestIDFromFullQuestID", 
    "makeQuestRerollToken", 
    "makeQuestRerollTokenByFullQuestID", 
    "makeRewardsQuestIDFromFullQuestID", 
    "makeRewardsQuestIDFromQuestID", 
    "makeUpcomingRewardsQuestID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts._CelebrityQuestTokenParts__splitQuestID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "questID", 
      "partsCount"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "3"
    ], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.getFullQuestIDSortKey

- Kind: method
- Signature: (cls, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.getFullQuestInfo

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.getFullQuestOrderInfo

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "fullQuestID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.getTypeFromFullQuestID

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "fullQuestID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.isBattleQuestID

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.isCelebrityFullQuestID

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "fullQuestID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.isDayQuestID

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.isRerollQuestsID

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 673, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.isRewardQuestID

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questID"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.makeQuestID

- Kind: method
- Signature: (cls, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 481, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.makeQuestIDFromDigits

- Kind: method
- Signature: (cls, typeNum, questNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "typeNum", 
      "questNum"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.makeQuestIDFromFullQuestID

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "fullQuestID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.makeQuestRerollToken

- Kind: method
- Signature: (cls, questInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "questInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.makeQuestRerollTokenByFullQuestID

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "fullQuestID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 577, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.makeRewardsQuestIDFromFullQuestID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "fullQuestID", 
      "fullReward"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 524, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.makeRewardsQuestIDFromQuestID

- Kind: method
- Signature: (cls, questID, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "questID", 
      "tokens"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 552, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.makeUpcomingRewardsQuestID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "dayNum", 
      "fullReward"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "holiday_ops/scripts/common/holiday_ops_common/ho_constants.py", 
    "first_line": 541, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.EVENT_BUS_SCOPE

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

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "_HOMainMenu__celebrityController", 
    "_HOMainMenu__friendsService", 
    "_HOMainMenu__getEntranceSoundEvent", 
    "_HOMainMenu__getExitSoundEvent", 
    "_HOMainMenu__getSoundStateValue", 
    "_HOMainMenu__getTabIdx", 
    "_HOMainMenu__guiLoader", 
    "_HOMainMenu__hoController", 
    "_HOMainMenu__itemsCache", 
    "_HOMainMenu__needHangarSwitch", 
    "_HOMainMenu__onAccountDataUpdated", 
    "_HOMainMenu__onDataUpdated", 
    "_HOMainMenu__onEditName", 
    "_HOMainMenu__onGoToFriendsView", 
    "_HOMainMenu__onHOCoinsUpdate", 
    "_HOMainMenu__onLevelChanged", 
    "_HOMainMenu__onMenuItemSelected", 
    "_HOMainMenu__onSwitchView", 
    "_HOMainMenu__onSyncCompleted", 
    "_HOMainMenu__onTokensChanged", 
    "_HOMainMenu__onTriggerHintsStateChanged", 
    "_HOMainMenu__recreateMenu", 
    "_HOMainMenu__serverSettingsChanged", 
    "_HOMainMenu__setAnimationEnd", 
    "_HOMainMenu__startLevelUp", 
    "_HOMainMenu__triggerHintsController", 
    "_HOMainMenu__tryToDestroyTooltip", 
    "_HOMainMenu__updateChangedView", 
    "_HOMainMenu__updateMenu", 
    "_HOMainMenu__updateRerollToken", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_initialize", 
    "_onLoaded", 
    "_onLoading", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__getEntranceSoundEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_menu_component.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__getExitSoundEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_menu_component.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__getSoundStateValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_menu_component.py", 
    "first_line": 313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__getTabIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_menu_component.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__needHangarSwitch

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "menuName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_menu_component.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__onAccountDataUpdated

- Kind: method
- Signature: (self, key, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_menu_component.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__onDataUpdated

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_menu_component.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__onEditName

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_menu_component.py", 
    "first_line": 347, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__onGoToFriendsView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_menu_component.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__onHOCoinsUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_menu_component.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__onLevelChanged

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_menu_component.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__onMenuItemSelected

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "menuName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_menu_component.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__onSwitchView

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "menuName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_menu_component.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__onSyncCompleted

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_menu_component.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__onTokensChanged

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokens"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_menu_component.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__onTriggerHintsStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_menu_component.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__recreateMenu

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_menu_component.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__serverSettingsChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_menu_component.py", 
    "first_line": 339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__setAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_menu_component.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__startLevelUp

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_menu_component.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__tryToDestroyTooltip

- Kind: method
- Signature: (self, tooltipIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tooltipIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_menu_component.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__updateChangedView

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_menu_component.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__updateMenu

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_menu_component.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__updateRerollToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_menu_component.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_menu_component.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_menu_component.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_menu_component.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_menu_component.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_menu_component.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_menu_component.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_menu_component.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_menu_component.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_HOMainTabsController__friendsService", 
    "_HOMainTabsController__giftMachineCtrl", 
    "_HOMainTabsController__hoController", 
    "_HOMainTabsController__itemsCache", 
    "_HOMainTabsController__triggerHintsController", 
    "_getModelCls", 
    "_getTabs", 
    "_updateChallenge", 
    "_updateFriendChallenge", 
    "_updateFriendGlade", 
    "_updateFriends", 
    "_updateGiftMachine", 
    "_updateGlade", 
    "_updateMarketplace", 
    "_updateRewards", 
    "getIsFriendHangar", 
    "selectTab", 
    "tabOrderKey", 
    "updateIsFriendHangar"
  ], 
  "bases": [
    "holiday_ops.gui.impl.tabs_controller.HOTabsController"
  ]
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController._getModelCls

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/tabs_controller.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController._getTabs

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/tabs_controller.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController._updateChallenge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController._updateFriendChallenge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController._updateFriendGlade

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController._updateFriends

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController._updateGiftMachine

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController._updateGlade

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController._updateMarketplace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController._updateRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController.getIsFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/tabs_controller.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController.selectTab

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/tabs_controller.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController.tabOrderKey

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/tabs_controller.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController.updateIsFriendHangar

- Kind: method
- Signature: (self, isFriendHangar)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isFriendHangar"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/tabs_controller.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HOWidgetTopMenu

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL_FRIEND_HANGAR", 
    "ALL_PLAYER_HANGAR", 
    "CHALLENGE", 
    "FRIENDS", 
    "FRIEND_CHALLENGE", 
    "FRIEND_GLADE", 
    "GIFT_MACHINE", 
    "GLADE", 
    "MARKETPLACE", 
    "REWARDS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_initialize", 
    "getCurrentView", 
    "getHasChangedViewAnimation", 
    "getHasEditNameButton", 
    "getIsAnimationLevelUp", 
    "getItemsMenu", 
    "getItemsMenuType", 
    "getStartIndexMenu", 
    "getTriggerHintTabsType", 
    "getWidgetFriendStatusType", 
    "getWidgetLevelProgressType", 
    "onEditName", 
    "onGoToFriendsList", 
    "setCurrentView", 
    "setHasChangedViewAnimation", 
    "setHasEditNameButton", 
    "setIsAnimationLevelUp", 
    "setItemsMenu", 
    "setStartIndexMenu", 
    "triggerHintTabs", 
    "widgetFriendStatus", 
    "widgetLevelProgress"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/ho_main_menu_model.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.getCurrentView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/ho_main_menu_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.getHasChangedViewAnimation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/ho_main_menu_model.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.getHasEditNameButton

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/ho_main_menu_model.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.getIsAnimationLevelUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/ho_main_menu_model.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.getItemsMenu

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/ho_main_menu_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.getItemsMenuType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/ho_main_menu_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.getStartIndexMenu

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/ho_main_menu_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.getTriggerHintTabsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/ho_main_menu_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.getWidgetFriendStatusType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/ho_main_menu_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.getWidgetLevelProgressType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/ho_main_menu_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.setCurrentView

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/ho_main_menu_model.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.setHasChangedViewAnimation

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/ho_main_menu_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.setHasEditNameButton

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/ho_main_menu_model.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.setIsAnimationLevelUp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/ho_main_menu_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.setItemsMenu

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/ho_main_menu_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.setStartIndexMenu

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/views/ho_main_menu_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.triggerHintTabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.widgetFriendStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.widgetLevelProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOps

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "HO_BANNER_FIRST_APPEARANCE_TIMESTAMP", 
    "HO_CELEBRITY_ADV_QUESTS_VISITED_MASK", 
    "HO_CELEBRITY_DAY_QUESTS_COMPLETED_MASK", 
    "HO_CELEBRITY_DAY_QUESTS_VISITED_MASK", 
    "HO_CHALLENGE_LAST_QUEST_COMPLETION_COUNT", 
    "HO_DAILY_QUESTS_VISITED", 
    "HO_FRIENDS_BANNER_SHOWN", 
    "HO_GIFT_MACHINE_BUY_TOKEN_VISITED", 
    "HO_GIFT_MACHINE_HINT_VISIBLE", 
    "HO_GUEST_ACTIVITY_SHOWN", 
    "HO_IS_HEADQUARTER_VISITED", 
    "HO_LAST_SEEN_COLLECTING_NOTIFY_TIME", 
    "HO_LAST_SEEN_FRIENDS_NOTIFY_TIME", 
    "HO_LAST_SEEN_NO_FRIENDS_NOTIFY_TIME", 
    "HO_MARKET_PLACE_PAGE_VISITED", 
    "HO_MAX_LEVEL_MESSAGE_CLOSE", 
    "HO_NO_FRIENDS_PAGE_RESET_TIME", 
    "HO_RESOURCE_COLLECTING_AVAILABLE", 
    "HO_RESOURCE_FRIENDS_COLLECTING_AVAILABLE", 
    "HO_REWARD_KIT_OPEN", 
    "HO_SACK_INFO_LAST_SELECTED", 
    "HO_SACK_INFO_VISITED", 
    "HO_SACK_OWNER_PAGE_VISITED", 
    "HO_SOMETHING_VISITED_TIMESTAMP", 
    "IS_MARKETPLACE_TUTORIAL_VISITED", 
    "MARKETPLACE_BANNER_VISIBLE", 
    "SETTINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_HolidayOpsAtmospherePresenter__hoController", 
    "getAtmosphereLevelLimits", 
    "getAtmosphereMaxLevelLimit", 
    "getLevel", 
    "getLevelProgress", 
    "getMaxLevel", 
    "getNextLevel", 
    "getPointsLimitByLevel", 
    "getReachedLevel", 
    "getTotalAtmospherePoints", 
    "isMaxLevel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter.getAtmosphereLevelLimits

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_level_helper.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter.getAtmosphereMaxLevelLimit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_level_helper.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter.getLevel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_level_helper.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter.getLevelProgress

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_level_helper.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter.getMaxLevel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_level_helper.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter.getNextLevel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_level_helper.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter.getPointsLimitByLevel

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_level_helper.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter.getReachedLevel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_level_helper.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter.getTotalAtmospherePoints

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_level_helper.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter.isMaxLevel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/ho_level_helper.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_navigationState", 
    "clear", 
    "closeMainViewInProcess", 
    "getCurrentMenuName", 
    "getCurrentObject", 
    "getNavigationState", 
    "onVSEObjectChanged", 
    "setCurrentMenuName", 
    "setObject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation.clear

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/navigation.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation.closeMainViewInProcess

- Kind: method
- Signature: (cls, isClose)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "isClose"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/navigation.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation.getCurrentMenuName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/navigation.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation.getCurrentObject

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/navigation.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation.getNavigationState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/navigation.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation.setCurrentMenuName

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/navigation.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation.setObject

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/navigation.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundConfigKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ENTRANCE_EVENT", 
    "EXIT_EVENT", 
    "STATE_GROUP", 
    "STATE_VALUE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 75, 
  "attribute_names": [
    "ADD_COLOR_FIR", 
    "ADD_TOY_BIG_GARLANDS", 
    "ADD_TOY_KITCHEN_ATTRACTION", 
    "ADD_TOY_KITCHEN_BBQ", 
    "ADD_TOY_KITCHEN_TABLE", 
    "ADD_TOY_SNOWTANK", 
    "ADD_TOY_SNOWTANK_LIGHT", 
    "ADD_TOY_TREE", 
    "ADD_TOY_TREE_DOWN", 
    "ALBUM_SELECT_2018", 
    "ALBUM_SELECT_2018_EXIT", 
    "ALBUM_SELECT_2019", 
    "ALBUM_SELECT_2019_EXIT", 
    "ALBUM_SELECT_2020", 
    "ALBUM_SELECT_2020_EXIT", 
    "ALBUM_SELECT_2021", 
    "ALBUM_SELECT_2021_EXIT", 
    "ALBUM_SELECT_2022", 
    "ALBUM_SELECT_2022_EXIT", 
    "ALBUM_SELECT_2023", 
    "ALBUM_SELECT_2023_EXIT", 
    "CELEBRITY", 
    "CELEBRITY_A", 
    "CELEBRITY_A_EXIT", 
    "CELEBRITY_CAT", 
    "CELEBRITY_CAT_EXIT", 
    "CELEBRITY_EXIT", 
    "CELEBRITY_HQ", 
    "CELEBRITY_HQ_EXIT", 
    "CELEBRITY_SCREEN_REWARD", 
    "CELEBRITY_SCREEN_REWARD_EXIT", 
    "CHALLENGE", 
    "CHALLENGE_EXIT", 
    "CHANGE_CITY_NAME", 
    "CITY_NAME_SELECTING_ENTER", 
    "ENTER_CUSTOM", 
    "FAIR", 
    "FAIR_EXIT", 
    "FRIENDS", 
    "FRIENDS_EXIT", 
    "FRIEND_HANGAR_ENTER", 
    "FRIEND_HANGAR_EXIT", 
    "GIFT_MACHINE_DEFAULT_TRANSITION", 
    "GIFT_MACHINE_SWITCH", 
    "GLADE", 
    "GLADE_EXIT", 
    "MARKETPLACE", 
    "MARKETPLACE_EXIT", 
    "REMOVE_COLOR_FIR", 
    "REMOVE_SACK_OWNER_EFFECT", 
    "REMOVE_TOY_EFFECT_CIRCLE", 
    "REMOVE_TOY_EFFECT_EXPL", 
    "REMOVE_TOY_EFFECT_SMALL", 
    "RESOURCES", 
    "RESOURCES_EXIT", 
    "REWARDS_LEVELS", 
    "REWARDS_LEVELS_EXIT", 
    "SACK_OWNER", 
    "SACK_OWNER_EXIT", 
    "SIDE_BAR_CLICK", 
    "SNOWTANK", 
    "SNOWTANK_EXIT", 
    "TAB_BAR_CLICK", 
    "TOYS", 
    "TOYS_EXIT", 
    "TRANSITION_CELEBRITY", 
    "TRANSITION_FAIR", 
    "TRANSITION_INSTALLATION", 
    "TRANSITION_RESOURCES", 
    "TRANSITION_TREE", 
    "TREE", 
    "TREE_EXIT", 
    "TUTORIAL_START", 
    "UNDER_SPACE", 
    "UNDER_SPACE_EXIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "CELEBRITY", 
    "CELEBRITY_A", 
    "CELEBRITY_HQ", 
    "CHALLENGE", 
    "FAIR", 
    "FRIENDS", 
    "FRIEND_HANGAR", 
    "FRIEND_HANGAR_ENTER", 
    "FRIEND_HANGAR_EXIT", 
    "HANGAR", 
    "HANGAR_VENDOR", 
    "HANGAR_VENDOR_ANIM", 
    "HANGAR_VENDOR_ANIM_OFF", 
    "HANGAR_VENDOR_ANIM_ON", 
    "HANGAR_VENDOR_MAIN", 
    "HANGAR_VENDOR_SHOP", 
    "MARKETPLACE", 
    "RESOURCES", 
    "REWARDS_LEVELS", 
    "SACK_OWNER", 
    "SNOWTANK", 
    "STATE_CELEBRITY", 
    "STATE_OVERLAY_HANGAR_GENERAL", 
    "STATE_OVERLAY_HANGAR_GENERAL_OFF", 
    "STATE_OVERLAY_HANGAR_GENERAL_ON", 
    "TOYS", 
    "TREE", 
    "UNDER_SPACE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundVars

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "RTPC_LEVEL_ATMOSPHERE", 
    "STATE_NEWYEAR_PLACE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_HolidayOpsSoundsManager__getCustomStateGroup", 
    "_HolidayOpsSoundsManager__getValueByKey", 
    "_HolidayOpsSoundsManager__playEvent", 
    "_hoController", 
    "clear", 
    "onEnterView", 
    "onExitView", 
    "playEvent", 
    "setEnterViewState", 
    "setFriendHangarState", 
    "setGiftMachineAnimState", 
    "setGiftMachineState", 
    "setHangarFilteredState", 
    "setHangarPlaceFriends", 
    "setOverlayState", 
    "setRTPC", 
    "setState", 
    "setSwitch"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getCustomStateGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getValueByKey

- Kind: method
- Signature: (self, keyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "keyName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager._HolidayOpsSoundsManager__playEvent

- Kind: method
- Signature: (self, eventKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.onEnterView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.onExitView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.playEvent

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.setEnterViewState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.setFriendHangarState

- Kind: method
- Signature: (cls, on)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "on"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.setGiftMachineAnimState

- Kind: method
- Signature: (cls, on)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "on"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.setGiftMachineState

- Kind: method
- Signature: (cls, isShop)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "isShop"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.setHangarFilteredState

- Kind: method
- Signature: (cls, on)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "on"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.setHangarPlaceFriends

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.setOverlayState

- Kind: method
- Signature: (cls, on)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "on"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.setRTPC

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.setState

- Kind: method
- Signature: (cls, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.setSwitch

- Kind: method
- Signature: (cls, group, switch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "group", 
      "switch"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/sounds/sounds.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_HolidayOpsState__DEFAULT_CAMERAS", 
    "_HolidayOpsState__friendsService", 
    "_HolidayOpsState__handleSelectedEntityUpdated", 
    "_HolidayOpsState__hangarSpace", 
    "_HolidayOpsState__hoController", 
    "_HolidayOpsState__restoreObjectCamera", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getView", 
    "_onEntered", 
    "_onExited", 
    "_switchCameraToTank", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.HolidayOpsNavigationMixin", 
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState._HolidayOpsState__handleSelectedEntityUpdated

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/states.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState._HolidayOpsState__restoreObjectCamera

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/states.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState._getView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/states.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState._onEntered

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/states.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState._onExited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/states.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState._switchCameraToTank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/states.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState.registerStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/states.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState.registerTransitions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/states.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "completedDayQuestsMask", 
    "completedQuestsCount", 
    "fullyCompletedDayQuestsMask", 
    "fullyCompletedQuestsCount", 
    "hasNewCompletedQuests", 
    "isChallengeCompleted", 
    "isInChallengeView", 
    "marathonQuests", 
    "onEnterChallenge", 
    "onExitChallenge", 
    "onQuestsUpdated", 
    "quests", 
    "questsCount", 
    "tokens"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.completedDayQuestsMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.completedQuestsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.fullyCompletedDayQuestsMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.fullyCompletedQuestsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.hasNewCompletedQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.isChallengeCompleted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.isInChallengeView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.marathonQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.onEnterChallenge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.onExitChallenge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.quests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.questsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.tokens

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "addBestFriend", 
    "bestFriendList", 
    "collectFriendResources", 
    "deleteBestFriend", 
    "enterFriendHangar", 
    "friendHangarSpaId", 
    "friendList", 
    "getBestFriendsResourceData", 
    "getFriendCollectingCooldownTime", 
    "getFriendName", 
    "getFriendState", 
    "getFriendTokens", 
    "hasBeenUpdatedOnce", 
    "isFriendOnline", 
    "isInFriendHangar", 
    "isServiceEnabled", 
    "leaveFriendHangar", 
    "maxBestFriendsCount", 
    "onBestFriendsUpdated", 
    "onFriendHangarEnter", 
    "onFriendHangarExit", 
    "onFriendServiceStateChanged", 
    "onSwitchFriendCollectingState", 
    "preLeaveFriendHangar", 
    "updateFriendList"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.addBestFriend

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.bestFriendList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.collectFriendResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 528, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.deleteBestFriend

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.enterFriendHangar

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.friendHangarSpaId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.friendList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.getBestFriendsResourceData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.getFriendCollectingCooldownTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.getFriendName

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.getFriendState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.getFriendTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 517, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.hasBeenUpdatedOnce

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.isFriendOnline

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 534, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.isInFriendHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.isServiceEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.leaveFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.maxBestFriendsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.preLeaveFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.updateFriendList

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader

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

### holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "checkForNewToys", 
    "checkForNewToysByType", 
    "checkForNewToysInSlot", 
    "chooseXPBonus", 
    "convertResources", 
    "currencies", 
    "customizationObjects", 
    "getAllCollectedToysId", 
    "getEnvironmentState", 
    "getFirstNonReceivedMarketPlaceCollectionData", 
    "getFriendsResourcesFinishVisited", 
    "getHangToyEffectEnabled", 
    "getHangarEdgeColor", 
    "getHangarNameMask", 
    "getInstalledToyInSlot", 
    "getIsPiggyOpenAnimationTriggered", 
    "getIsResourcesFinishVisited", 
    "getLastViewedTab", 
    "getLevel", 
    "getNumberOfSlotsByType", 
    "getPiggyTokensCount", 
    "getResourceTypeFrom", 
    "getResourceTypeTo", 
    "getSlotDescrs", 
    "getTokenCount", 
    "getToyDescr", 
    "getToysBySlot", 
    "hangToy", 
    "isDogObtainTokenReceived", 
    "isEnabled", 
    "isFinished", 
    "isMaxAtmosphereLevel", 
    "isRestoringSlots", 
    "isSackOwnerTokenReceived", 
    "isSacksMarkerShown", 
    "isSuspended", 
    "isTokenReceived", 
    "onBoughtToy", 
    "onCustomizationObjectLevelUp", 
    "onDataUpdated", 
    "onLevelsUpdated", 
    "onSacksMarkerShow", 
    "onServerSettingsChanged", 
    "onStateChanged", 
    "onStateInitialized", 
    "onUpdateSlots", 
    "onWidgetLevelUpAnimationEnd", 
    "prepareNotifications", 
    "requester", 
    "resourceCollecting", 
    "sacksHelper", 
    "sendSeenToys", 
    "serverSettings", 
    "setCustomizationObjectLevelUp", 
    "setFriendsResourcesFinishVisited", 
    "setHangToyEffectEnabled", 
    "setIsPiggyOpenAnimationTriggered", 
    "setIsResourcesFinishVisited", 
    "setIsSacksMarker", 
    "setLastViewedTab", 
    "setPiggyTokensCount", 
    "setResourceTypeFrom", 
    "setResourceTypeTo", 
    "setSomethingVisited", 
    "setWidgetLevelUpAnimationEnd", 
    "showStateMessage", 
    "surpriseBannerHelper"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFestivityController"
  ]
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.checkForNewToys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.checkForNewToysByType

- Kind: method
- Signature: (self, objectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "objectType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.checkForNewToysInSlot

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.chooseXPBonus

- Kind: method
- Signature: (self, choiceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "choiceID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.convertResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "initialResourceID", 
      "receivedResourceID", 
      "initialValue", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.customizationObjects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getAllCollectedToysId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getEnvironmentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getHangToyEffectEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getHangarEdgeColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getHangarNameMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getInstalledToyInSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getIsResourcesFinishVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getLastViewedTab

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "menuName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getNumberOfSlotsByType

- Kind: method
- Signature: (self, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getPiggyTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getResourceTypeFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getResourceTypeTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getSlotDescrs

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getTokenCount

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getToyDescr

- Kind: method
- Signature: (toyID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "toyID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getToysBySlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.hangToy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.isDogObtainTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.isMaxAtmosphereLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.isRestoringSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.isSackOwnerTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.isSacksMarkerShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.isSuspended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.isTokenReceived

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.prepareNotifications

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokens"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.resourceCollecting

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.sacksHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.sendSeenToys

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.setCustomizationObjectLevelUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.setFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.setHangToyEffectEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self, isTriggered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isTriggered"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.setIsResourcesFinishVisited

- Kind: method
- Signature: (self, isVisited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisited"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.setIsSacksMarker

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.setLastViewedTab

- Kind: method
- Signature: (self, menuName, tabName, isReset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "menuName", 
      "tabName", 
      "isReset"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.setPiggyTokensCount

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "amount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.setResourceTypeFrom

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.setResourceTypeTo

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resource"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.setSomethingVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.showStateMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.surpriseBannerHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "checkForGuestARequirements", 
    "checkForMarketplaceRequirements", 
    "checkForTournamentRequirements", 
    "getActiveMenuTabs", 
    "hide", 
    "onStateChanged", 
    "setActiveSidebarTabs", 
    "triggerHintsState"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController.checkForGuestARequirements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "withoutResourceCheck"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController.checkForMarketplaceRequirements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "withoutHintSkippedCheck"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController.checkForTournamentRequirements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "withoutHintSkippedCheck"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController.getActiveMenuTabs

- Kind: method
- Signature: (self, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController.hide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController.setActiveSidebarTabs

- Kind: method
- Signature: (self, model, menuName, tabName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "menuName", 
      "tabName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController.triggerHintsState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache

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

### holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.LevelUpAnimation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "CHANGED_VIEW", 
    "END", 
    "START"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### holiday_ops.gui.impl.lobby.ho_menu_component.MenuTriggerHints

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "DECORATIONZONES", 
    "GUESTA", 
    "MARKETPLACE", 
    "NONE", 
    "TOURNAMENT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### holiday_ops.gui.impl.lobby.ho_menu_component.NyMenuGiftTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_NyMenuGiftTooltip__hoController", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.NyMenuGiftTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.NyMenuGiftTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/tooltips/ny_menu_gift_tooltip.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.NyMenuGiftTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.NyMenuGiftTooltip"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.TriggerHintsStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "DECORATION_ZONES", 
    "GUESTA", 
    "MARKETPLACE", 
    "NONE", 
    "RESOURCES", 
    "TOURNAMENT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### holiday_ops.gui.impl.lobby.ho_menu_component.TypeView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CHANGE", 
    "WELCOME", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent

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

### holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent", 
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

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_WidgetFriendStatusHelper__connectionMgr", 
    "_WidgetFriendStatusHelper__friendsService", 
    "_WidgetFriendStatusHelper__getEvents", 
    "_WidgetFriendStatusHelper__onFriendHangarUpdate", 
    "_WidgetFriendStatusHelper__subscribe", 
    "_WidgetFriendStatusHelper__unsubscribe", 
    "_WidgetFriendStatusHelper__updateFriendOnlineStatus", 
    "_WidgetFriendStatusHelper__updateWidgetModel", 
    "clear", 
    "initialize", 
    "viewModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper._WidgetFriendStatusHelper__getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_main_widget_helpers.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper._WidgetFriendStatusHelper__onFriendHangarUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_main_widget_helpers.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper._WidgetFriendStatusHelper__subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_main_widget_helpers.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper._WidgetFriendStatusHelper__unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_main_widget_helpers.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper._WidgetFriendStatusHelper__updateFriendOnlineStatus

- Kind: method
- Signature: (self, user)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "user"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_main_widget_helpers.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper._WidgetFriendStatusHelper__updateWidgetModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_main_widget_helpers.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_main_widget_helpers.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_main_widget_helpers.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper"
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_WidgetLevelProgressHelper__friendsService", 
    "_WidgetLevelProgressHelper__getEvents", 
    "_WidgetLevelProgressHelper__hoController", 
    "_WidgetLevelProgressHelper__initWidgetModel", 
    "_WidgetLevelProgressHelper__onAnimationEnd", 
    "_WidgetLevelProgressHelper__onDataUpdated", 
    "_WidgetLevelProgressHelper__onFriendHangarUpdate", 
    "_WidgetLevelProgressHelper__reset", 
    "_WidgetLevelProgressHelper__subscribe", 
    "_WidgetLevelProgressHelper__unsubscribe", 
    "_WidgetLevelProgressHelper__updateHangarName", 
    "_WidgetLevelProgressHelper__updateWidgetLevel", 
    "clear", 
    "createToolTipContent", 
    "initialize", 
    "update", 
    "viewModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper._WidgetLevelProgressHelper__getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_main_widget_helpers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper._WidgetLevelProgressHelper__initWidgetModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_main_widget_helpers.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper._WidgetLevelProgressHelper__onAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_main_widget_helpers.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper._WidgetLevelProgressHelper__onDataUpdated

- Kind: method
- Signature: (self, keys, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "keys", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_main_widget_helpers.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper._WidgetLevelProgressHelper__onFriendHangarUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_main_widget_helpers.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper._WidgetLevelProgressHelper__reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_main_widget_helpers.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper._WidgetLevelProgressHelper__subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_main_widget_helpers.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper._WidgetLevelProgressHelper__unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_main_widget_helpers.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper._WidgetLevelProgressHelper__updateHangarName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_main_widget_helpers.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper._WidgetLevelProgressHelper__updateWidgetLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_main_widget_helpers.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_main_widget_helpers.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper.createToolTipContent

- Kind: method
- Signature: (event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_main_widget_helpers.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_main_widget_helpers.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_main_widget_helpers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper"
}

### holiday_ops.gui.impl.lobby.ho_menu_component._MainViewStateObserver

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

### holiday_ops.gui.impl.lobby.ho_menu_component._MainViewStateObserver.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component._MainViewStateObserver", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_menu_component.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component._MainViewStateObserver.isObservingState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component._MainViewStateObserver", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_menu_component.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component._MainViewStateObserver.onEnterState

- Kind: method
- Signature: (self, state, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.ho_menu_component._MainViewStateObserver", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/ho_menu_component.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.fillStringsArray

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

### holiday_ops.gui.impl.lobby.ho_menu_component.getHOGeneralConfig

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

### holiday_ops.gui.impl.lobby.ho_menu_component.getLobbyStateMachine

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

### holiday_ops.gui.impl.lobby.ho_menu_component.getMainMenuName

- Kind: function
- Signature: (stateID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "stateID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/states.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.ho_menu_component.showHOHangarNameSelectionWindow

- Kind: function
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/shared/event_dispatcher.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings._getValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings._readSection (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings._readUserSection (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings._setValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.clearCache (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.clearVersionedRules (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.completeVersionedRules (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.convert (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getBattleHints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getCounters (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getFavorites (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getFilter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getFilterDefault (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getFilterDefaults (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getManualData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getNewbieHints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getNotificationDefault (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getNotifications (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getSessionSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getSettingsDefault (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getUIFlag (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.isCleanPC (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.rebindKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.setBattleHints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.setCounters (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.setFavorites (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.setFilter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.setManualData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.setNewbieHints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.setNotifications (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.setSessionSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.setSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.setUIFlag (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.BaseStateObserver — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.BaseStateObserver.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.BaseStateObserver — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.BaseStateObserver.isObservingState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.BaseStateObserver — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.BaseStateObserver.onEnterState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.BaseStateObserver — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.BaseStateObserver.onExitState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.BaseStateObserver — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.BaseStateObserver.onStateChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.BaseStateObserver — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts._CelebrityQuestTokenParts__splitQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.getFullQuestIDSortKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.getFullQuestInfo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.getFullQuestOrderInfo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.getTypeFromFullQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.isBattleQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.isCelebrityFullQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.isDayQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.isRerollQuestsID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.isRewardQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.makeQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.makeQuestIDFromDigits (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.makeQuestIDFromFullQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.makeQuestRerollToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.makeQuestRerollTokenByFullQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.makeRewardsQuestIDFromFullQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.makeRewardsQuestIDFromQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts.makeUpcomingRewardsQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.CelebrityQuestTokenParts — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__getEntranceSoundEvent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__getExitSoundEvent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__getSoundStateValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__getTabIdx (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__needHangarSwitch (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__onAccountDataUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__onDataUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__onEditName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__onGoToFriendsView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__onHOCoinsUpdate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__onLevelChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__onMenuItemSelected (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__onSwitchView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__onSyncCompleted (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__onTokensChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__onTriggerHintsStateChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__recreateMenu (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__serverSettingsChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__setAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__startLevelUp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__tryToDestroyTooltip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__updateChangedView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__updateMenu (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._HOMainMenu__updateRerollToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._getCallbacks (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._getListeners (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._onLoaded (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainMenu — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController._getModelCls (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController._getTabs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController._updateChallenge (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController._updateFriendChallenge (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController._updateFriendGlade (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController._updateFriends (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController._updateGiftMachine (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController._updateGlade (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController._updateMarketplace (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController._updateRewards (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController.getIsFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController.selectTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController.tabOrderKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController.updateIsFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOMainTabsController — INHERITS → holiday_ops.gui.impl.tabs_controller.HOTabsController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.HOWidgetTopMenu — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.getCurrentView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.getHasChangedViewAnimation (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.getHasEditNameButton (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.getIsAnimationLevelUp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.getItemsMenu (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.getItemsMenuType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.getStartIndexMenu (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.getTriggerHintTabsType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.getWidgetFriendStatusType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.getWidgetLevelProgressType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.setCurrentView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.setHasChangedViewAnimation (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.setHasEditNameButton (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.setIsAnimationLevelUp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.setItemsMenu (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.setStartIndexMenu (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.triggerHintTabs (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.widgetFriendStatus (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel.widgetLevelProgress (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.HoMainMenuModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter.getAtmosphereLevelLimits (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter.getAtmosphereMaxLevelLimit (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter.getLevelProgress (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter.getMaxLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter.getNextLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter.getPointsLimitByLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter.getReachedLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter.getTotalAtmospherePoints (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter.isMaxLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsAtmospherePresenter — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation.closeMainViewInProcess (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation.getCurrentMenuName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation.getCurrentObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation.getNavigationState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation.setCurrentMenuName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation.setObject (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsNavigation — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundConfigKeys — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundEvents — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundStates — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundVars — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getCustomStateGroup (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager._HolidayOpsSoundsManager__getValueByKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager._HolidayOpsSoundsManager__playEvent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.onEnterView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.onExitView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.playEvent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.setEnterViewState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.setFriendHangarState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.setGiftMachineAnimState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.setGiftMachineState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.setHangarFilteredState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.setHangarPlaceFriends (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.setOverlayState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.setRTPC (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.setState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager.setSwitch (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsSoundsManager — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState._HolidayOpsState__handleSelectedEntityUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState._HolidayOpsState__restoreObjectCamera (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState._getView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState._onEntered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState._onExited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState._switchCameraToTank (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState.registerStates (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState.registerTransitions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState — INHERITS → gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOpsState — INHERITS → holiday_ops.gui.impl.lobby.states.HolidayOpsNavigationMixin (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.HolidayOps — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.onEnterChallenge (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.onExitChallenge (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.completedDayQuestsMask (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.completedQuestsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.fullyCompletedDayQuestsMask (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.fullyCompletedQuestsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.hasNewCompletedQuests (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.isChallengeCompleted (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.isInChallengeView (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.marathonQuests (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.quests (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.questsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController.tokens (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.ICelebritySceneController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.addBestFriend (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.collectFriendResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.deleteBestFriend (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.enterFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.getBestFriendsResourceData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.getFriendCollectingCooldownTime (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.getFriendName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.getFriendState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.getFriendTokens (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.isFriendOnline (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.leaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.preLeaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.updateFriendList (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.bestFriendList (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.friendHangarSpaId (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.friendList (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.hasBeenUpdatedOnce (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.isInFriendHangar (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.isServiceEnabled (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController.maxBestFriendsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IFriendServiceController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader.entitiesFactory (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader.formatters (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader.layoutManager (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader.resourceManager (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader.scale (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader.systemLocale (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader.tutorial (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader.uiLogger (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader.windowsManager (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsController — INHERITS → skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController.checkForGuestARequirements (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController.checkForMarketplaceRequirements (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController.checkForTournamentRequirements (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController.getActiveMenuTabs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController.hide (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController.setActiveSidebarTabs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController.triggerHintsState (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IHolidayOpsTriggerHintsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache.update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache.items (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.LevelUpAnimation — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.MenuTriggerHints — INHERITS → enum.Enum (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.NyMenuGiftTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.NyMenuGiftTooltip._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.NyMenuGiftTooltip — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_menu_component.NyMenuGiftTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.NyMenuGiftTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.TriggerHintsStates — INHERITS → enum.IntEnum (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.TypeView — INHERITS → enum.Enum (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._constructChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._getChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._getChildComponents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._getRoot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._initChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._prepareChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._prepareChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._registerChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._removeChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._setChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent._unregisterChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent.getChildByPosId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent.prepare (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent.setEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent.dependencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent.dependents (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper._WidgetFriendStatusHelper__getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper._WidgetFriendStatusHelper__onFriendHangarUpdate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper._WidgetFriendStatusHelper__subscribe (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper._WidgetFriendStatusHelper__unsubscribe (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper._WidgetFriendStatusHelper__updateFriendOnlineStatus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper._WidgetFriendStatusHelper__updateWidgetModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper.initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetFriendStatusHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper._WidgetLevelProgressHelper__getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper._WidgetLevelProgressHelper__initWidgetModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper._WidgetLevelProgressHelper__onAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper._WidgetLevelProgressHelper__onDataUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper._WidgetLevelProgressHelper__onFriendHangarUpdate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper._WidgetLevelProgressHelper__reset (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper._WidgetLevelProgressHelper__subscribe (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper._WidgetLevelProgressHelper__unsubscribe (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper._WidgetLevelProgressHelper__updateHangarName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper._WidgetLevelProgressHelper__updateWidgetLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper.initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper.update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.ho_menu_component.WidgetLevelProgressHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component._MainViewStateObserver — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component._MainViewStateObserver.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component._MainViewStateObserver — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component._MainViewStateObserver.isObservingState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component._MainViewStateObserver — DECLARES_METHOD → holiday_ops.gui.impl.lobby.ho_menu_component._MainViewStateObserver.onEnterState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.ho_menu_component._MainViewStateObserver — INHERITS → frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.ho_menu_component — IMPORTS → Event (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.ho_menu_component — IMPORTS → helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.ho_menu_component — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:55:05Z | runtime_introspection | Read-only REPL inventory: 390 symbols and 388 relationships.
