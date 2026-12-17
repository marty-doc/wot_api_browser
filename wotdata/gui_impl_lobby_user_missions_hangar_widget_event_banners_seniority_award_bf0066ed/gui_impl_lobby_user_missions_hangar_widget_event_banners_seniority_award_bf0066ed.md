# gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner runtime API

- Module: gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:24:06Z
- Symbols: 157
- Resources: 0

## Runtime symbols

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "AccountSettings", 
    "EventBannerState", 
    "EventBannersContainer", 
    "HANGAR_ALIASES", 
    "IEventsService", 
    "ISeniorityAwardsController", 
    "NotificationPriorityLevel", 
    "R", 
    "SeniorityAwards", 
    "SeniorityAwardsBannerTooltip", 
    "SeniorityAwardsEventBanner", 
    "StandardEventBanner", 
    "SystemMessages", 
    "_ACTIVE_STATES", 
    "_INTRO_BORDER_COLOR", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "showEntryPointUnavailableError", 
    "showSeniorityAwards"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings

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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings", 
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

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannerState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ANNOUNCE", 
    "FINISHED", 
    "INACTIVE", 
    "INTRO", 
    "IN_PROGRESS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannerState._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannerState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/constants/event_banner_state.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannersContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_instance", 
    "events", 
    "getEventBanner", 
    "registerEventBanner", 
    "startPersistentListening", 
    "unregisterEventBanner"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannersContainer.events

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannersContainer"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannersContainer.getEventBanner

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannersContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/event_banners_container.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannersContainer.registerEventBanner

- Kind: method
- Signature: (self, eventBannerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannersContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventBannerCls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/event_banners_container.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannersContainer.startPersistentListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannersContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/event_banners_container.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannersContainer.unregisterEventBanner

- Kind: method
- Signature: (self, eventBannerCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannersContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventBannerCls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/event_banners_container.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.HANGAR_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 52, 
  "attribute_names": [
    "ALERT_MESSAGE_BLOCK", 
    "AMMUNITION_PANEL", 
    "AMMUNITION_PANEL_INJECT", 
    "AMMUNITION_SETUP_VIEW_INJECT", 
    "AMMUNITION_SETUP_VIEW_VEHICLE_PARAMS", 
    "BATTLEPASS_TANK_CAROUSEL", 
    "BATTLE_MATTERS_ENTRY_POINT", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CAROUSEL_EVENT_ENTRY_HOLDER", 
    "CHALLENGES_EVENT_BANNER", 
    "CREW_PANEL_INJECT", 
    "EPICBATTLE_TANK_CAROUSEL", 
    "EPIC_PRIME_TIME", 
    "EPIC_WIDGET", 
    "EVENT_BAN_INFO_COMPONENT", 
    "EVENT_COINS_COMPONENT", 
    "EVENT_CREW_BOOSTER_COMPONENT", 
    "EVENT_CREW_HEALING_COMPONENT", 
    "EVENT_QUESTS_COMPONENT", 
    "EVENT_TANK_RENT_COMPONENT", 
    "HE20_EVENT_ENTRY_POINT", 
    "HEADER", 
    "LIVE_OPS_WEB_EVENTS_ENTRY_POINT", 
    "MAPBOX_TANK_CAROUSEL", 
    "PERSONAL_RESERVES_WIDGET_INJECT", 
    "PLAYER_SATISFACTION_WIDGET", 
    "POST_PROGRESSION_CMP_INJECT", 
    "POST_PROGRESSION_INJECT", 
    "POST_PROGRESSION_VEHICLE_PARAMS", 
    "POST_PROGRESSION_VIEW", 
    "PRESTIGE_PROGRESS_WIDGET", 
    "PROGRESSIVE_REWARD_WIDGET", 
    "RANKED_PRIME_TIME", 
    "RANKED_TANK_CAROUSEL", 
    "RANKED_WIDGET", 
    "RESEARCH_PANEL", 
    "RESOURCE_WELL_EVENT_BANNER", 
    "SENIORITY_AWARDS_EVENT_BANNER", 
    "STRONGHOLD_EVENT_BANNER", 
    "TANK_CAROUSEL", 
    "TANK_CAROUSEL_UI", 
    "VEHICLE_PARAMETERS", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_MIXED", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_NEGATIVE", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_NONE", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_POSITIVE", 
    "VEH_PARAM_RENDERER_STATE_ADVANCED", 
    "VEH_PARAM_RENDERER_STATE_EXTRA", 
    "VEH_PARAM_RENDERER_STATE_LINE_SEPARATOR", 
    "VEH_PARAM_RENDERER_STATE_SEPARATOR", 
    "VEH_PARAM_RENDERER_STATE_SIMPLE_BOTTOM", 
    "VEH_PARAM_RENDERER_STATE_SIMPLE_TOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "finalize", 
    "getEntries", 
    "getEntryData", 
    "isAvailable", 
    "onEventsListChanged", 
    "startListening", 
    "stopListening", 
    "updateEntries"
  ], 
  "bases": [
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService.getEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService.getEntryData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService.startListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService.stopListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService.updateEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/services/__init__.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "claimReward", 
    "claimVehicleRewardTokenPattern", 
    "completedSeniorityAwardsQuests", 
    "config", 
    "getAvailableVehicleSelectionRewards", 
    "getCategoryForQuests", 
    "getSACoin", 
    "getSeniorityLevel", 
    "getTestGroupForQuests", 
    "getVehicleSelectionQuestReward", 
    "getVehicleSelectionRewards", 
    "getVehiclesForSelectionCount", 
    "isAvailable", 
    "isEligibleToReward", 
    "isEntryPointActive", 
    "isEntryPointEnabled", 
    "isNeedToShowNotificationBullet", 
    "isNeedToShowRewardNotification", 
    "isNotificationBlocked", 
    "isNotificationClockOn", 
    "isRewardReceived", 
    "isVehicleSelectionAvailable", 
    "isVehicleSelectionQuestCompleted", 
    "markRewardReceived", 
    "maxCategory", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onQuestsReceived", 
    "onUpdated", 
    "onVehicleSelectionChanged", 
    "pendingReminderTimestamp", 
    "rewardCategory", 
    "showRewardHangarNotification", 
    "testGroup", 
    "timeLeft", 
    "vehicleSelectionQuestPattern", 
    "vehicleSelectionQuestPrefix", 
    "vehicleSelectionToken", 
    "yearTier", 
    "yearsInGame"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.claimReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3735, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.claimVehicleRewardTokenPattern

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.completedSeniorityAwardsQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.getAvailableVehicleSelectionRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.getCategoryForQuests

- Kind: method
- Signature: (self, completedQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "completedQuests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3759, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.getSACoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.getSeniorityLevel

- Kind: method
- Signature: (completedQuests, regexp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "completedQuests", 
      "regexp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.getTestGroupForQuests

- Kind: method
- Signature: (self, completedQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "completedQuests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3755, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.getVehicleSelectionQuestReward

- Kind: method
- Signature: (self, vehicleRewardId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleRewardId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3731, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.getVehicleSelectionRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3723, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.getVehiclesForSelectionCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.isEligibleToReward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.isEntryPointActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.isEntryPointEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.isNeedToShowNotificationBullet

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.isNeedToShowRewardNotification

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.isNotificationBlocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.isNotificationClockOn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.isRewardReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.isVehicleSelectionAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.isVehicleSelectionQuestCompleted

- Kind: method
- Signature: (self, vehicleRewardId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleRewardId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.markRewardReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.maxCategory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.pendingReminderTimestamp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.rewardCategory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.showRewardHangarNotification

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.testGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.timeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.vehicleSelectionQuestPattern

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.vehicleSelectionQuestPrefix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.vehicleSelectionToken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.yearTier

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.yearsInGame

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.NotificationPriorityLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.NotificationPriorityLevel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "priority"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/notifications.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwards

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "FIRST_BANNER_ENTERING_MADE", 
    "IS_BANNER_FIRST_APPEARANCE_SEEN", 
    "IS_WELCOME_SCREEN_SHOWN", 
    "SETTINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_SeniorityAwardsBannerTooltip__seniorityCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_getModel", 
    "_getView", 
    "_onLoading", 
    "_update", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/tooltips/seniority_awards_banner_tooltip.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip._getModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/tooltips/seniority_awards_banner_tooltip.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip._getView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/tooltips/seniority_awards_banner_tooltip.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/tooltips/seniority_awards_banner_tooltip.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip._update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/tooltips/seniority_awards_banner_tooltip.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "NAME", 
    "_SeniorityAwardsEventBanner__isBannerSettingSet", 
    "_SeniorityAwardsEventBanner__setBannerSetting", 
    "_eventsService", 
    "_getState", 
    "_hasRewardsToClaim", 
    "_onUpdate", 
    "_seniorityCtrl", 
    "bannerState", 
    "borderColor", 
    "createToolTipContent", 
    "inProgressDescription", 
    "introDescription", 
    "isBannerAvailable", 
    "onAppear", 
    "onClick", 
    "onDisappear", 
    "playAppearAnim", 
    "prepare", 
    "title"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner._SeniorityAwardsEventBanner__isBannerSettingSet

- Kind: method
- Signature: (self, settingName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settingName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/seniority_awards_event_banner.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner._SeniorityAwardsEventBanner__setBannerSetting

- Kind: method
- Signature: (self, settingName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settingName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/seniority_awards_event_banner.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner._getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/seniority_awards_event_banner.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner._hasRewardsToClaim

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/seniority_awards_event_banner.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner._onUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/seniority_awards_event_banner.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner.bannerState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner.borderColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner.createToolTipContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/seniority_awards_event_banner.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner.inProgressDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner.introDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner.isBannerAvailable

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/seniority_awards_event_banner.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner.onAppear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/seniority_awards_event_banner.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner.onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/seniority_awards_event_banner.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner.onDisappear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/seniority_awards_event_banner.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner.playAppearAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/seniority_awards_event_banner.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner.title

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "bannerState", 
    "borderColor", 
    "eventEndDate", 
    "eventStartDate", 
    "fillModel", 
    "hasRewards", 
    "iconsPath", 
    "inProgressDescription", 
    "introDescription", 
    "isMode", 
    "playAppearAnim", 
    "timerText", 
    "timerValue", 
    "title", 
    "videosPath"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.base_event_banner.BaseEventBanner"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.bannerState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.borderColor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.eventEndDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.eventStartDate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.fillModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/standard_event_banner.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.hasRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.iconsPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.inProgressDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.introDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.isMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.playAppearAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.timerText

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.timerValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.title

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.videosPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner._INTRO_BORDER_COLOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.showEntryPointUnavailableError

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
    "filename": "scripts/client/gui/impl/lobby/user_missions/hangar_widget/event_banners/seniority_awards_event_banner.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.showSeniorityAwards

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

- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannerState — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannerState._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannerState — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannersContainer — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannersContainer.getEventBanner (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannersContainer — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannersContainer.registerEventBanner (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannersContainer — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannersContainer.startPersistentListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannersContainer — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannersContainer.unregisterEventBanner (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannersContainer — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannersContainer.events (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.EventBannersContainer — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.HANGAR_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService.finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService.getEntries (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService.getEntryData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService.startListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService.stopListening (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService.updateEntries (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService.isAvailable (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.IEventsService — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.claimReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.getAvailableVehicleSelectionRewards (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.getCategoryForQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.getSACoin (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.getSeniorityLevel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.getTestGroupForQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.getVehicleSelectionQuestReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.getVehicleSelectionRewards (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.isVehicleSelectionQuestCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.markRewardReceived (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.claimVehicleRewardTokenPattern (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.completedSeniorityAwardsQuests (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.config (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.getVehiclesForSelectionCount (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.isAvailable (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.isEligibleToReward (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.isEntryPointActive (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.isEntryPointEnabled (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.isNeedToShowNotificationBullet (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.isNeedToShowRewardNotification (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.isNotificationBlocked (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.isNotificationClockOn (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.isRewardReceived (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.isVehicleSelectionAvailable (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.maxCategory (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.pendingReminderTimestamp (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.rewardCategory (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.showRewardHangarNotification (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.testGroup (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.timeLeft (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.vehicleSelectionQuestPattern (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.vehicleSelectionQuestPrefix (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.vehicleSelectionToken (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.yearTier (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController.yearsInGame (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.ISeniorityAwardsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.NotificationPriorityLevel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip._getModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip._getView (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip._update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsBannerTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner._SeniorityAwardsEventBanner__isBannerSettingSet (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner._SeniorityAwardsEventBanner__setBannerSetting (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner._getState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner._hasRewardsToClaim (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner._onUpdate (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner.isBannerAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner.onAppear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner.onClick (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner.onDisappear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner.prepare (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner.bannerState (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner.borderColor (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner.inProgressDescription (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner.introDescription (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner.playAppearAnim (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner.title (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwardsEventBanner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.SeniorityAwards — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.fillModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.bannerState (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.borderColor (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.eventEndDate (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.eventStartDate (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.hasRewards (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.iconsPath (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.inProgressDescription (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.introDescription (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.isMode (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.playAppearAnim (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.timerText (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.timerValue (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.title (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner.videosPath (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner.StandardEventBanner — INHERITS → gui.impl.lobby.user_missions.hangar_widget.event_banners.base_event_banner.BaseEventBanner (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.event_banners.seniority_awards_event_banner — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:24:06Z | runtime_introspection | Read-only REPL inventory: 157 symbols and 156 relationships.
