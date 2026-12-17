# gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter runtime API

- Module: gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:24:09Z
- Symbols: 373
- Resources: 0

## Runtime symbols

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "AccountSettings", 
    "AppearAnimationState", 
    "BaseBattlePassEntryPointView", 
    "BattlePassCompletedTooltipView", 
    "BattlePassInProgressTooltipView", 
    "BattlePassModel", 
    "BattlePassNoChapterTooltipView", 
    "BattlePassPresenter", 
    "BigWorld", 
    "IBattlePassController", 
    "IBattlePassService", 
    "IHangarSpace", 
    "IS_BATTLE_PASS_START_ANIMATION_SEEN", 
    "Optional", 
    "OverlapCtrlMixin", 
    "R", 
    "Set", 
    "TooltipPositionerMixin", 
    "UserMissionChildPresenter", 
    "UserMissionGroups", 
    "ViewComponent", 
    "WidgetState", 
    "_LastEntryState", 
    "_SPACE_CREATED_UPDATE_DELAY", 
    "_g_entryLastState", 
    "absolute_import", 
    "dependency", 
    "findFirst", 
    "getPresentLevel", 
    "getTimeExpirations", 
    "isExtraChapterSeen", 
    "isExtraContentResolved", 
    "isHolidayChapterSeen", 
    "isUmgExtraChapterSeen", 
    "setHolidayChapterSeen", 
    "setUmgExtraChapterSeen", 
    "showBattlePass", 
    "typing"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings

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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AppearAnimationState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "PLAYED", 
    "READY", 
    "WAITING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "_BaseBattlePassEntryPointView__battlePass", 
    "_BaseBattlePassEntryPointView__itemsCache", 
    "_BaseBattlePassEntryPointView__onAwardViewClose", 
    "_BaseBattlePassEntryPointView__settingsCore", 
    "_addListeners", 
    "_getCurrentArenaBonusType", 
    "_getEvents", 
    "_getListeners", 
    "_getNotChosenRewardCount", 
    "_getQueueType", 
    "_getTooltip", 
    "_onChapterChanged", 
    "_onClick", 
    "_onOffersUpdated", 
    "_onPointsUpdated", 
    "_removeListeners", 
    "_start", 
    "_stop", 
    "_updateData", 
    "battlePassState", 
    "chapterID", 
    "currentLevel", 
    "cycle", 
    "freePoints", 
    "hasExtra", 
    "isBought", 
    "isChapterChosen", 
    "isCompleted", 
    "isHoliday", 
    "isPaused", 
    "isPostProgressionActive", 
    "level", 
    "onPrbEntitySwitched", 
    "progress", 
    "seasonNum"
  ], 
  "bases": [
    "gui.prb_control.entities.listener.IGlobalListener", 
    "helpers.events_handler.EventsHandler"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._BaseBattlePassEntryPointView__onAwardViewClose

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_entry_point_view.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_entry_point_view.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._getCurrentArenaBonusType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_entry_point_view.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_entry_point_view.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_entry_point_view.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_entry_point_view.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._getQueueType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_entry_point_view.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._getTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_entry_point_view.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._onChapterChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_entry_point_view.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_entry_point_view.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._onOffersUpdated

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_entry_point_view.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._onPointsUpdated

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_entry_point_view.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_entry_point_view.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_entry_point_view.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_entry_point_view.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._updateData

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_entry_point_view.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.battlePassState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.chapterID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.currentLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.cycle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.freePoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.hasExtra

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.isBought

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.isChapterChosen

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.isCompleted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.isHoliday

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.isPaused

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.isPostProgressionActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/battle_pass_entry_point_view.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.progress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.seasonNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassCompletedTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_BattlePassCompletedTooltipView__battlePass", 
    "_BattlePassCompletedTooltipView__isAvailableTankmen", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassCompletedTooltipView._BattlePassCompletedTooltipView__isAvailableTankmen

- Kind: method
- Signature: (self, shopPackages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassCompletedTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shopPackages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/tooltips/battle_pass_completed_tooltip_view.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassCompletedTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassCompletedTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/tooltips/battle_pass_completed_tooltip_view.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassCompletedTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassCompletedTooltipView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_BattlePassInProgressTooltipView__battlePass", 
    "_BattlePassInProgressTooltipView__battleRoyaleController", 
    "_BattlePassInProgressTooltipView__battleType", 
    "_BattlePassInProgressTooltipView__createBattleRoyalePointsBlock", 
    "_BattlePassInProgressTooltipView__getAwards", 
    "_BattlePassInProgressTooltipView__getBattleRoyalePoints", 
    "_BattlePassInProgressTooltipView__lobbyContext", 
    "_BattlePassInProgressTooltipView__updateBattleRoyalePoints", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_customBattleTypeIcon", 
    "_hasRewardPoints", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__createBattleRoyalePointsBlock

- Kind: method
- Signature: (self, pointsByMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pointsByMode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__getAwards

- Kind: method
- Signature: (self, chapterID, rewardsList, level, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "chapterID", 
      "rewardsList", 
      "level", 
      "bonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__getBattleRoyalePoints

- Kind: method
- Signature: (self, gameMode, externapPoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gameMode", 
      "externapPoints"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__updateBattleRoyalePoints

- Kind: method
- Signature: (self, model, availableBPTier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "availableBPTier"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView._customBattleTypeIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView._hasRewardPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/tooltips/battle_pass_in_progress_tooltip_view.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "_initialize", 
    "getAppearAnimationState", 
    "getChapterID", 
    "getHasExtraChapter", 
    "getIsBought", 
    "getIsExtraChapter", 
    "getIsExtraChapterHighlighted", 
    "getIsHoliday", 
    "getIsPaused", 
    "getLastSeenStateType", 
    "getLevelPoints", 
    "getSeason", 
    "getTimeLeft", 
    "getTooltipID", 
    "getWidgetState", 
    "lastSeenState", 
    "onIntroAnimationPlayed", 
    "onOpenBattlePass", 
    "onWidgetUnmounted", 
    "setAppearAnimationState", 
    "setChapterID", 
    "setHasExtraChapter", 
    "setIsBought", 
    "setIsExtraChapter", 
    "setIsExtraChapterHighlighted", 
    "setIsHoliday", 
    "setIsPaused", 
    "setLevelPoints", 
    "setSeason", 
    "setTimeLeft", 
    "setTooltipID", 
    "setWidgetState"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.user_missions.widget.base_battle_pass_model.BaseBattlePassModel"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/battle_pass_model.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getAppearAnimationState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/battle_pass_model.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/battle_pass_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getHasExtraChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/battle_pass_model.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getIsBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/battle_pass_model.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getIsExtraChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/battle_pass_model.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getIsExtraChapterHighlighted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/battle_pass_model.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getIsHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/battle_pass_model.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getIsPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/battle_pass_model.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getLastSeenStateType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/battle_pass_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getLevelPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/battle_pass_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/battle_pass_model.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/battle_pass_model.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getTooltipID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/battle_pass_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getWidgetState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/battle_pass_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.lastSeenState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setAppearAnimationState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/battle_pass_model.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setChapterID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/battle_pass_model.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setHasExtraChapter

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/battle_pass_model.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setIsBought

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/battle_pass_model.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setIsExtraChapter

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/battle_pass_model.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setIsExtraChapterHighlighted

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/battle_pass_model.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setIsHoliday

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/battle_pass_model.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setIsPaused

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/battle_pass_model.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setLevelPoints

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/battle_pass_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setSeason

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/battle_pass_model.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setTimeLeft

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/battle_pass_model.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setTooltipID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/battle_pass_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setWidgetState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/battle_pass_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassNoChapterTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_BattlePassNoChapterTooltipView__battlePassController", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassNoChapterTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassNoChapterTooltipView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/battle_pass/tooltips/battle_pass_no_chapter_tooltip_view.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassNoChapterTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassNoChapterTooltipView"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "GROUP", 
    "_BattlePassPresenter__battlePass", 
    "_BattlePassPresenter__hangarSpace", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createInProgressTooltipView", 
    "_delayedUpdateAfterSpaceCreated", 
    "_fillLastSeen", 
    "_fillModel", 
    "_fillViewModel", 
    "_finalize", 
    "_getAppearAnimationState", 
    "_getEvents", 
    "_getTimeLeft", 
    "_getUncompletedExtraChapterID", 
    "_getWidgetState", 
    "_hasExtraChapter", 
    "_isIntroAnimationPlayed", 
    "_needToRemindExtraChapter", 
    "_needToShowExtraIntro", 
    "_onBattlePassChanged", 
    "_onClick", 
    "_onIntroAnimationPlayed", 
    "_onLoading", 
    "_onOffersUpdated", 
    "_onPointsUpdated", 
    "_onSpaceCreate", 
    "_onWidgetUnmounted", 
    "_preInitModel", 
    "_rawUpdate", 
    "_savePresenterLastState", 
    "_updateData", 
    "_updateOptional", 
    "_updateViewModel", 
    "battlePassService", 
    "createToolTipContent", 
    "hasDeferModelUpdate", 
    "isVisible", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter", 
    "gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin", 
    "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin", 
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._createInProgressTooltipView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._delayedUpdateAfterSpaceCreated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._fillLastSeen

- Kind: method
- Signature: (self, tx, chapterID, points, level, rewards, rewardsHash)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "tx", 
      "chapterID", 
      "points", 
      "level", 
      "rewards", 
      "rewardsHash"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._fillModel

- Kind: method
- Signature: (self, tx, chapterID, points, limit, level, rewardsHash)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "tx", 
      "chapterID", 
      "points", 
      "limit", 
      "level", 
      "rewardsHash"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._fillViewModel

- Kind: method
- Signature: (self, tx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._getAppearAnimationState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._getTimeLeft

- Kind: method
- Signature: (self, chapterID, widgetState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "widgetState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._getUncompletedExtraChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._getWidgetState

- Kind: method
- Signature: (self, isBattlePassExtraChapterSeen, isBattlePassHolidayChapterSeen)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isBattlePassExtraChapterSeen", 
      "isBattlePassHolidayChapterSeen"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._hasExtraChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._isIntroAnimationPlayed

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._needToRemindExtraChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._needToShowExtraIntro

- Kind: method
- Signature: (self, isBattlePassExtraChapterSeen)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isBattlePassExtraChapterSeen"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._onBattlePassChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._onIntroAnimationPlayed

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._onOffersUpdated

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._onPointsUpdated

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._onSpaceCreate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._onWidgetUnmounted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._preInitModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._rawUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._savePresenterLastState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rewards", 
      "rewardsHash"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._updateData

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._updateOptional

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._updateViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter.hasDeferModelUpdate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 112, 
  "attribute_names": [
    "activateChapter", 
    "canChooseAnyReward", 
    "getAwardsInterval", 
    "getBattlePassCost", 
    "getChapterConfig", 
    "getChapterExpiration", 
    "getChapterIDs", 
    "getChapterIndex", 
    "getChapterLevelInterval", 
    "getChapterRemainingTime", 
    "getChapterStarterPack", 
    "getChapterState", 
    "getChapterStyleProgress", 
    "getChapterToTankmenScreen", 
    "getCompletedCyclesCount", 
    "getCurrentChapterID", 
    "getCurrentCollectionId", 
    "getCurrentLevel", 
    "getCurrentLevelWithPostProgress", 
    "getExtraChapterIDs", 
    "getFinalOfferTime", 
    "getFinalOfferTimeLeft", 
    "getFreeFinalRewardTypes", 
    "getFreePoints", 
    "getFullChapterPoints", 
    "getHolidayChapterID", 
    "getLevelByPoints", 
    "getLevelInChapter", 
    "getLevelPoints", 
    "getLevelProgression", 
    "getLevelsConfig", 
    "getMainChapterIDs", 
    "getMaxLevelInChapter", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardsIter", 
    "getPackedAwardsInterval", 
    "getPaidFinalRewardTypes", 
    "getPerBattlePoints", 
    "getPerBattleRoyalePoints", 
    "getPointsDiffForVehicle", 
    "getPointsInChapter", 
    "getPostProgressionChapterID", 
    "getProgressionByPoints", 
    "getRegularChapterIDs", 
    "getRewardLogic", 
    "getRewardTypes", 
    "getSeasonFinishTime", 
    "getSeasonID", 
    "getSeasonNum", 
    "getSeasonStartTime", 
    "getSeasonTimeLeft", 
    "getSingleAward", 
    "getSpecialTankmen", 
    "getSpecialVehicleCapBonus", 
    "getSpecialVehicles", 
    "getState", 
    "getStylesConfig", 
    "getSupportedArenaBonusTypes", 
    "getTankmenEntitlements", 
    "getTankmenScreenID", 
    "getTankmenScreens", 
    "getVehicleCapBonus", 
    "getVehicleProgression", 
    "getVisibleGameModes", 
    "hasActiveChapter", 
    "hasAnyOfferGiftToken", 
    "hasExtra", 
    "hasMaxPointsOnVehicle", 
    "isActive", 
    "isAllMainChaptersBought", 
    "isBought", 
    "isChapterActive", 
    "isChapterCompleted", 
    "isChapterExists", 
    "isChooseRewardEnabled", 
    "isCompleted", 
    "isDisabled", 
    "isEnabled", 
    "isExtraChapter", 
    "isFinalLevel", 
    "isGameModeEnabled", 
    "isHoliday", 
    "isNeedToTakeReward", 
    "isOfferEnabled", 
    "isPaused", 
    "isPostProgressionActive", 
    "isProgressionOnVehiclePossible", 
    "isRareLevel", 
    "isRegularProgressionCompleted", 
    "isSeasonFinished", 
    "isSeasonStarted", 
    "isSpecialVehicle", 
    "isValidBattleType", 
    "isVisible", 
    "isVoicedTankman", 
    "onBattlePassIsBought", 
    "onBattlePassSettingsChange", 
    "onChapterChanged", 
    "onEntitlementCacheUpdated", 
    "onExtraChapterExpired", 
    "onFinalRewardStateChange", 
    "onLevelUp", 
    "onOffersUpdated", 
    "onPointsUpdated", 
    "onRewardSelectChange", 
    "onSeasonStateChanged", 
    "onSelectTokenUpdated", 
    "onVehiclesPointsUpdated", 
    "replaceOfferByReward", 
    "takeAllRewards", 
    "takeRewardForLevel", 
    "tankmenCacheUpdate"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "seasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "chapterId", 
      "fromLevel", 
      "toLevel", 
      "awardType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "free"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2680, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2666, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2787, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2704, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2582, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2757, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2761, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2771, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "chapterId", 
      "fromLevel", 
      "toLevel", 
      "awardType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "free"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gameMode", 
      "vehCompDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "gameMode", 
      "vehCompDesc", 
      "needPlacesWithoutPoints"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "29", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "gameMode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2698, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2586, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "chapterID", 
      "points", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2694, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2742, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "chapterId", 
      "level", 
      "awardType", 
      "needSort"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "free", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2637, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gameMode"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2718, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2688, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2684, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "seasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2672, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "awardType", 
      "chapterId", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2654, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2495, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "chapterID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaBonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2612, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2555, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "chapterId", 
      "awardType", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2609, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2748, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prbEntity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankmanGroupName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2790, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2644, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "chapterID", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2778, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isWaiting"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "finalize", 
    "isVisible", 
    "onBattlePassChanged", 
    "startListening", 
    "stopListening"
  ], 
  "bases": [
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassService.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassService.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassService.startListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassService.stopListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotId", 
      "areaId", 
      "regionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPremium"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isPremium", 
      "attrs", 
      "premiumExpiryTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isPremium", 
      "forceRefresh"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "consumer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 438, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "outfit", 
      "showWaitingBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "outfit"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/__init__.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IS_BATTLE_PASS_START_ANIMATION_SEEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_MIN_WINDOW_HEIGHT", 
    "_MIN_WINDOW_WIDTH", 
    "_OverlapCtrlMixin__ACTIVE_WINDOW_STATUSES", 
    "_OverlapCtrlMixin__RESTRICTED_LAYERS", 
    "_OverlapCtrlMixin__overlayCtrl", 
    "_finalize", 
    "_getEvents", 
    "_hangarSpace", 
    "_onOverlayStateChanged", 
    "_onSpaceCreate", 
    "_onVisibleRouteChanged", 
    "_onWindowStatusChanged", 
    "_rawUpdate", 
    "_updateAll", 
    "_updateViewModelIfNeeded", 
    "_updateWindowOverlapped", 
    "deferUpdate", 
    "hasDeferModelUpdate", 
    "initOverlapCtrl", 
    "isUpdateQueued", 
    "onWidgetUnmounted", 
    "queueUpdate", 
    "readyForAnimations"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/overlap_ctrl.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/overlap_ctrl.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin._onOverlayStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/overlap_ctrl.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin._onSpaceCreate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/overlap_ctrl.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin._onVisibleRouteChanged

- Kind: method
- Signature: (self, routeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "routeInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/overlap_ctrl.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin._onWindowStatusChanged

- Kind: method
- Signature: (self, _, newStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "newStatus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/overlap_ctrl.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin._rawUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/overlap_ctrl.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin._updateAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/overlap_ctrl.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin._updateViewModelIfNeeded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/overlap_ctrl.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin._updateWindowOverlapped

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/overlap_ctrl.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin.deferUpdate

- Kind: method
- Signature: (self, updMethod, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "updMethod"
    ], 
    "code_flags": 16399, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/overlap_ctrl.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin.hasDeferModelUpdate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin.initOverlapCtrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/overlap_ctrl.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin.isUpdateQueued

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin.onWidgetUnmounted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/overlap_ctrl.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin.queueUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/overlap_ctrl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin.readyForAnimations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.Set

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.set", 
    "typing.MutableSet"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.TooltipPositionerMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_TooltipPositionerMixin__onWindowPositionChanged", 
    "createToolTip"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.TooltipPositionerMixin._TooltipPositionerMixin__onWindowPositionChanged

- Kind: method
- Signature: (self, uniqueID, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.TooltipPositionerMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uniqueID"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/tooltip_positioner.py", 
    "first_line": 5, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.TooltipPositionerMixin.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.TooltipPositionerMixin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/tooltip_positioner.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.UserMissionChildPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "GROUP", 
    "_notifyVisibilityChanged", 
    "_widgetService", 
    "isVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.UserMissionChildPresenter._notifyVisibilityChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.UserMissionChildPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/base_child_presenter.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.UserMissionChildPresenter.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.UserMissionChildPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/base_child_presenter.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.UserMissionGroups

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BATTLE_PASS", 
    "EVENTS", 
    "MISSIONS", 
    "PERSONAL_MISSIONS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent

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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent", 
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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.WidgetState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "COMPLETED", 
    "INTRO", 
    "PROGRESSION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter._LastEntryState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getRewardsHash", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter._LastEntryState.getRewardsHash

- Kind: method
- Signature: (self, currentRewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter._LastEntryState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currentRewards"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter._LastEntryState.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter._LastEntryState", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "rewards", 
      "level", 
      "pointsEarned", 
      "chapterID", 
      "rewardsHash"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "0", 
      "0", 
      "0", 
      "0"
    ], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/presenters/battle_pass_presenter.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter._SPACE_CREATED_UPDATE_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter._g_entryLastState

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    {
      "name": "chapterID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "rewards", 
      "type": "__builtin__.set"
    }, 
    {
      "name": "pointsEarned", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "rewardsHash", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter._LastEntryState"
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "function_or_None", 
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.getPresentLevel

- Kind: function
- Signature: (rawLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rawLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/battle_pass_common.py", 
    "first_line": 403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.getTimeExpirations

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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.isExtraChapterSeen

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
    "filename": "scripts/client/gui/impl/lobby/battle_pass/common.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.isExtraContentResolved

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

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.isHolidayChapterSeen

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
    "filename": "scripts/client/gui/impl/lobby/battle_pass/common.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.isUmgExtraChapterSeen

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
    "filename": "scripts/client/gui/impl/lobby/battle_pass/common.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.setHolidayChapterSeen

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
    "filename": "scripts/client/gui/impl/lobby/battle_pass/common.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.setUmgExtraChapterSeen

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
    "filename": "scripts/client/gui/impl/lobby/battle_pass/common.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.showBattlePass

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.AppearAnimationState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._BaseBattlePassEntryPointView__onAwardViewClose (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._addListeners (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._getCurrentArenaBonusType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._getListeners (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._getQueueType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._getTooltip (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._onChapterChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._onClick (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._onOffersUpdated (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._onPointsUpdated (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._start (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._stop (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView._updateData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.battlePassState (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.chapterID (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.currentLevel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.cycle (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.freePoints (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.hasExtra (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.isBought (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.isChapterChosen (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.isCompleted (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.isHoliday (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.isPaused (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.isPostProgressionActive (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.level (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.progress (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView.seasonNum (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BaseBattlePassEntryPointView — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassCompletedTooltipView — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassCompletedTooltipView._BattlePassCompletedTooltipView__isAvailableTankmen (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassCompletedTooltipView — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassCompletedTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassCompletedTooltipView — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassCompletedTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassCompletedTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__createBattleRoyalePointsBlock (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__getAwards (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__getBattleRoyalePoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView._BattlePassInProgressTooltipView__updateBattleRoyalePoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView._hasRewardPoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView._customBattleTypeIcon (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassInProgressTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getAppearAnimationState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getChapterID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getHasExtraChapter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getIsBought (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getIsExtraChapter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getIsExtraChapterHighlighted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getIsHoliday (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getIsPaused (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getLastSeenStateType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getLevelPoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getSeason (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getTimeLeft (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getTooltipID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.getWidgetState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setAppearAnimationState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setChapterID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setHasExtraChapter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setIsBought (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setIsExtraChapter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setIsExtraChapterHighlighted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setIsHoliday (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setIsPaused (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setLevelPoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setSeason (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setTimeLeft (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setTooltipID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.setWidgetState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel.lastSeenState (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassModel — INHERITS → gui.impl.gen.view_models.views.lobby.user_missions.widget.base_battle_pass_model.BaseBattlePassModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassNoChapterTooltipView — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassNoChapterTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassNoChapterTooltipView — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassNoChapterTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassNoChapterTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._createInProgressTooltipView (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._delayedUpdateAfterSpaceCreated (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._fillLastSeen (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._fillModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._fillViewModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._getAppearAnimationState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._getTimeLeft (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._getUncompletedExtraChapterID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._getWidgetState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._hasExtraChapter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._isIntroAnimationPlayed (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._needToRemindExtraChapter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._needToShowExtraIntro (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._onBattlePassChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._onClick (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._onIntroAnimationPlayed (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._onOffersUpdated (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._onPointsUpdated (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._onSpaceCreate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._onWidgetUnmounted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._preInitModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._rawUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._savePresenterLastState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._updateData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._updateOptional (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter._updateViewModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter.isVisible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter.hasDeferModelUpdate (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter — INHERITS → gui.impl.lobby.battle_pass.battle_pass_entry_point_view.BaseBattlePassEntryPointView (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.BattlePassPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isActive (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isBought (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isPaused (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isVisible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassService.finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassService.isVisible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassService.startListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassService.stopListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IBattlePassService — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.destroy (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.getAnchorParams (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.refreshSpace (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.removeVehicle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.spaceLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.updateVehicle (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.inited (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.isModelLoaded (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.isPremium (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.space (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.spaceID (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.spaceInited (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.spacePath (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.videoCameraController (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace.visibilityMask (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin._onOverlayStateChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin._onSpaceCreate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin._onVisibleRouteChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin._onWindowStatusChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin._rawUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin._updateAll (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin._updateViewModelIfNeeded (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin._updateWindowOverlapped (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin.deferUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin.initOverlapCtrl (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin.onWidgetUnmounted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin.queueUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin.hasDeferModelUpdate (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin.isUpdateQueued (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin.readyForAnimations (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.OverlapCtrlMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.Set — INHERITS → __builtin__.set (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.Set — INHERITS → typing.MutableSet (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.TooltipPositionerMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.TooltipPositionerMixin._TooltipPositionerMixin__onWindowPositionChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.TooltipPositionerMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.TooltipPositionerMixin.createToolTip (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.TooltipPositionerMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.UserMissionChildPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.UserMissionChildPresenter._notifyVisibilityChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.UserMissionChildPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.UserMissionChildPresenter.isVisible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.UserMissionChildPresenter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.UserMissionGroups — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter.WidgetState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter._LastEntryState — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter._LastEntryState.getRewardsHash (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter._LastEntryState — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter._LastEntryState.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter._LastEntryState — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter — EXPOSES_RUNTIME_INSTANCE → gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter._LastEntryState (Instance found in module global namespace)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.presenters.battle_pass_presenter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:24:09Z | runtime_introspection | Read-only REPL inventory: 373 symbols and 369 relationships.
