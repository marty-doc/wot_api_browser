# comp7.notification.listeners runtime API

- Module: comp7.notification.listeners
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:58:18Z
- Symbols: 226
- Resources: 0

## Runtime symbols

### comp7.notification.listeners

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "AccountSettings", 
    "BaseReminderListener", 
    "COMP7_BOND_EQUIPMENT_REMINDER_SHOWN_TIMESTAMP", 
    "COMP7_LAST_MASKOT_WITH_SEEN_REWARD", 
    "COMP7_LAST_SEASON_WITH_SEEN_REWARD", 
    "COMP7_MASKOT_ID", 
    "Comp7BondEquipmentDecorator", 
    "Comp7OfferTokenListener", 
    "Comp7RewardsSelectionView", 
    "IComp7Controller", 
    "IGuiLoader", 
    "MessageDecorator", 
    "NOTIFICATION_TYPE", 
    "Notifiable", 
    "NotificationData", 
    "NotificationPriorityLevel", 
    "R", 
    "SimpleNotifier", 
    "TokensRewardsView", 
    "ViewStatus", 
    "YearlyRewardsView", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "g_clientUpdateManager", 
    "hasAvailableOfferTokens", 
    "partial", 
    "time_utils"
  ]
}

### comp7.notification.listeners.AccountSettings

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

### comp7.notification.listeners.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.AccountSettings", 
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

### comp7.notification.listeners.BaseReminderListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_cmpNotifications", 
    "_createDecorator", 
    "_createNotificationData", 
    "_getNotificationId", 
    "_getNotificationType", 
    "_notify", 
    "_notifyOrRemove", 
    "_removeNotification"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

### comp7.notification.listeners.BaseReminderListener._cmpNotifications

- Kind: method
- Signature: (self, new, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.BaseReminderListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "new", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.BaseReminderListener._createDecorator

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.BaseReminderListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.BaseReminderListener._createNotificationData

- Kind: method
- Signature: (self, **ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.BaseReminderListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 499, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### comp7.notification.listeners.BaseReminderListener._getNotificationId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.BaseReminderListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 510, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.BaseReminderListener._getNotificationType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.BaseReminderListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.BaseReminderListener._notify

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.BaseReminderListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isStateChanged"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 524, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### comp7.notification.listeners.BaseReminderListener._notifyOrRemove

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.BaseReminderListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isAdding", 
      "isStateChanged"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### comp7.notification.listeners.BaseReminderListener._removeNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.BaseReminderListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/listeners.py", 
    "first_line": 518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.COMP7_BOND_EQUIPMENT_REMINDER_SHOWN_TIMESTAMP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.notification.listeners.COMP7_LAST_MASKOT_WITH_SEEN_REWARD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.notification.listeners.COMP7_LAST_SEASON_WITH_SEEN_REWARD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.notification.listeners.COMP7_MASKOT_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.notification.listeners.Comp7BondEquipmentDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_Comp7BondEquipmentDecorator__comp7Controller", 
    "_Comp7BondEquipmentDecorator__getButtonState", 
    "_Comp7BondEquipmentDecorator__itemsCache", 
    "_Comp7BondEquipmentDecorator__onItemsSyncCompleted", 
    "_Comp7BondEquipmentDecorator__updateEntityButtons", 
    "_make", 
    "clear", 
    "getGroup", 
    "getSavedData", 
    "getType", 
    "isPinned", 
    "isShouldCountOnlyOnce"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator"
  ]
}

### comp7.notification.listeners.Comp7BondEquipmentDecorator._Comp7BondEquipmentDecorator__getButtonState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7BondEquipmentDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/notification/decorators.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.Comp7BondEquipmentDecorator._Comp7BondEquipmentDecorator__onItemsSyncCompleted

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7BondEquipmentDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/notification/decorators.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7.notification.listeners.Comp7BondEquipmentDecorator._Comp7BondEquipmentDecorator__updateEntityButtons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7BondEquipmentDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/notification/decorators.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.Comp7BondEquipmentDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7BondEquipmentDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "comp7/scripts/client/comp7/notification/decorators.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.Comp7BondEquipmentDecorator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7BondEquipmentDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/notification/decorators.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.Comp7BondEquipmentDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7BondEquipmentDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/notification/decorators.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.Comp7BondEquipmentDecorator.getSavedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7BondEquipmentDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/notification/decorators.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.Comp7BondEquipmentDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7BondEquipmentDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/notification/decorators.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.Comp7BondEquipmentDecorator.isPinned

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7BondEquipmentDecorator", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/notification/decorators.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.Comp7BondEquipmentDecorator.isShouldCountOnlyOnce

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7BondEquipmentDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/notification/decorators.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.Comp7OfferTokenListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_Comp7OfferTokenListener__ENTITY_ID", 
    "_Comp7OfferTokenListener__TEMPLATE", 
    "_Comp7OfferTokenListener__TYPE", 
    "_Comp7OfferTokenListener__addNotifier", 
    "_Comp7OfferTokenListener__comp7Controller", 
    "_Comp7OfferTokenListener__getTimeToStart", 
    "_Comp7OfferTokenListener__guiLoader", 
    "_Comp7OfferTokenListener__noNoftifyRewardSelectionViews", 
    "_Comp7OfferTokenListener__noNoftifyRewardViews", 
    "_Comp7OfferTokenListener__noNotifyViewTypes", 
    "_Comp7OfferTokenListener__onComp7ConfigChanged", 
    "_Comp7OfferTokenListener__onTokensUpdate", 
    "_Comp7OfferTokenListener__onViewStatusChanged", 
    "_Comp7OfferTokenListener__tryNotify", 
    "_createDecorator", 
    "_createNotificationData", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners.BaseReminderListener", 
    "gui.shared.utils.scheduled_notifications.Notifiable"
  ]
}

### comp7.notification.listeners.Comp7OfferTokenListener._Comp7OfferTokenListener__addNotifier

- Kind: method
- Signature: (self, notificationTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7OfferTokenListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notificationTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/notification/listeners.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.Comp7OfferTokenListener._Comp7OfferTokenListener__getTimeToStart

- Kind: method
- Signature: (self, startDate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7OfferTokenListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "startDate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/notification/listeners.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.Comp7OfferTokenListener._Comp7OfferTokenListener__onComp7ConfigChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7OfferTokenListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/notification/listeners.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7.notification.listeners.Comp7OfferTokenListener._Comp7OfferTokenListener__onTokensUpdate

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7OfferTokenListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/notification/listeners.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7.notification.listeners.Comp7OfferTokenListener._Comp7OfferTokenListener__onViewStatusChanged

- Kind: method
- Signature: (self, viewID, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7OfferTokenListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewID", 
      "status"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/notification/listeners.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.Comp7OfferTokenListener._Comp7OfferTokenListener__tryNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7OfferTokenListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/notification/listeners.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.Comp7OfferTokenListener._createDecorator

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7OfferTokenListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/notification/listeners.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.Comp7OfferTokenListener._createNotificationData

- Kind: method
- Signature: (self, priority, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7OfferTokenListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "priority"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/notification/listeners.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### comp7.notification.listeners.Comp7OfferTokenListener.start

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7OfferTokenListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/notification/listeners.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.Comp7OfferTokenListener.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7OfferTokenListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/notification/listeners.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.Comp7RewardsSelectionView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_Comp7RewardsSelectionView__getSelectedMetaTabId", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getDefaultTab", 
    "_getRewardType", 
    "_getTypesSortKey", 
    "_helper", 
    "_processReceivedRewards"
  ], 
  "bases": [
    "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase"
  ]
}

### comp7.notification.listeners.Comp7RewardsSelectionView._Comp7RewardsSelectionView__getSelectedMetaTabId

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7RewardsSelectionView", 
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

### comp7.notification.listeners.Comp7RewardsSelectionView._getDefaultTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7RewardsSelectionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_selection_screen.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.Comp7RewardsSelectionView._getRewardType

- Kind: method
- Signature: (self, reward)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7RewardsSelectionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reward"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_selection_screen.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.Comp7RewardsSelectionView._getTypesSortKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7RewardsSelectionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_selection_screen.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.Comp7RewardsSelectionView._processReceivedRewards

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Comp7RewardsSelectionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "result"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_selection_screen.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.IComp7Controller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 73, 
  "attribute_names": [
    "activityPoints", 
    "banDuration", 
    "bans", 
    "battleModifiers", 
    "getActualSeasonNumber", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getMaxAvailableSeasonPoints", 
    "getMaxRankNumberForSeason", 
    "getPlatoonMaxRankRestriction", 
    "getPlatoonRankRestriction", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRanksConfig", 
    "getRatingForSeason", 
    "getReceivedSeasonPoints", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "getStatsSeasonsKeys", 
    "getViewData", 
    "getYearlyRewards", 
    "hasActiveSeason", 
    "hasEnoughReadyToFightVehicles", 
    "hasPlayableVehicle", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isElite", 
    "isEliteForSeason", 
    "isEnabled", 
    "isFrozen", 
    "isInPreannounceState", 
    "isModePrbActive", 
    "isOffline", 
    "isQualificationActive", 
    "isQualificationCalculationRating", 
    "isQualificationPassedInSeason", 
    "isQualificationResultsProcessing", 
    "isQualificationSquadAllowed", 
    "isSuitableVehicle", 
    "isSuperSquadEnabled", 
    "isTrainingEnabled", 
    "isVehicleBanEnabled", 
    "leaderboard", 
    "onBanUpdated", 
    "onComp7RanksConfigChanged", 
    "onComp7RewardsConfigChanged", 
    "onEntitlementsUpdateFailed", 
    "onEntitlementsUpdated", 
    "onModeConfigChanged", 
    "onNewMaxRank", 
    "onOfflineStatusUpdated", 
    "onQualificationBattlesUpdated", 
    "onQualificationStateUpdated", 
    "onRankUpdated", 
    "onSeasonPointsUpdated", 
    "onStatusTick", 
    "onStatusUpdated", 
    "preannounceSeasonId", 
    "progression", 
    "qualificationBattlesNumber", 
    "qualificationBattlesStatuses", 
    "qualificationState", 
    "rating", 
    "remainingOfferTokensNotifications", 
    "subModes", 
    "tryToShowSeasonStatistics", 
    "updateEntitlementsCache", 
    "vehicleCopiesInfo", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### comp7.notification.listeners.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "now", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "squadSize"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "poiName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewAlias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "includePreannounced"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "force", 
      "retryTimes"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IComp7Controller"
}

### comp7.notification.listeners.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IComp7Controller", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.IGuiLoader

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

### comp7.notification.listeners.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IGuiLoader"
}

### comp7.notification.listeners.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IGuiLoader", 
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

### comp7.notification.listeners.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IGuiLoader"
}

### comp7.notification.listeners.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.IGuiLoader", 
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

### comp7.notification.listeners.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IGuiLoader"
}

### comp7.notification.listeners.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IGuiLoader"
}

### comp7.notification.listeners.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IGuiLoader"
}

### comp7.notification.listeners.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IGuiLoader"
}

### comp7.notification.listeners.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IGuiLoader"
}

### comp7.notification.listeners.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IGuiLoader"
}

### comp7.notification.listeners.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.IGuiLoader"
}

### comp7.notification.listeners.MessageDecorator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_make", 
    "getGroup", 
    "getOrder", 
    "getSavedData", 
    "getType", 
    "update"
  ], 
  "bases": [
    "notification.decorators._NotificationDecorator"
  ]
}

### comp7.notification.listeners.MessageDecorator._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.MessageDecorator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.MessageDecorator.getGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.MessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.MessageDecorator.getOrder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.MessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.MessageDecorator.getSavedData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.MessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.MessageDecorator.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.MessageDecorator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.MessageDecorator.update

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.MessageDecorator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/notification/decorators.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.NOTIFICATION_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "ADVENT_CALENDAR_DOORS_AVAILABLE", 
    "AUCTION_STAGE_FINISH", 
    "AUCTION_STAGE_START", 
    "BATTLE_MATTERS_TASK_REMINDER", 
    "BATTLE_PASS_SWITCH_CHAPTER_REMINDER", 
    "CHALLENGES_REMINDER", 
    "CHALLENGES_START", 
    "CLAN_APP", 
    "CLAN_APPS", 
    "CLAN_APP_ACTION", 
    "CLAN_INVITE", 
    "CLAN_INVITES", 
    "CLAN_INVITE_ACTION", 
    "COLLECTIONS_ENTRY", 
    "COLLECTIONS_RENEW", 
    "COMP7_OFFER_TOKENS", 
    "EMAIL_CONFIRMATION_REMINDER", 
    "EXCHANGE_RATE_GOLD_DISCOUNT", 
    "EXCHANGE_RATE_XP_DISCOUNT", 
    "FREE_XP_VEHICLE_OBTAINED", 
    "FRIENDSHIP_RQ", 
    "HO_FRIEND_RESOURCE_COLLECTING_AVAILABLE", 
    "HO_FRIEND_RESOURCE_REMINDER", 
    "HO_MARKETPLACE_AVAILABLE", 
    "HO_NO_FRIENDS_REMINDER", 
    "HO_RESOURCE_REMINDER", 
    "HO_SACK_OWNER_REMINDER", 
    "INVITE", 
    "LOOTBOX_SYSTEM_START", 
    "MESSAGE", 
    "MISSING_EVENTS", 
    "OPEN_BUNDLE_ENTRY", 
    "OTG_REWARD_AVAILABLE", 
    "PRESTIGE_FIRST_ENTRY", 
    "PROGRESSIVE_REWARD", 
    "RANGE", 
    "RECRUIT_REMINDER", 
    "RESOURCE_WELL_START", 
    "SENIORITY_AWARDS_QUEST", 
    "SENIORITY_AWARDS_TOKENS", 
    "SENIORITY_AWARDS_VEHICLE_SELECTION", 
    "UNDEFINED", 
    "VEH_SKILL_TREE_PERK_AVAILABLE", 
    "WGNC_POP_UP", 
    "WINBACK_SELECTABLE_REWARD_AVAILABLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.notification.listeners.Notifiable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addNotificator", 
    "addNotificators", 
    "clearNotification", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.notification.listeners.Notifiable.addNotificator

- Kind: method
- Signature: (self, notificator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Notifiable", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "notificator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.Notifiable.addNotificators

- Kind: method
- Signature: (self, *notificators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7.notification.listeners.Notifiable.clearNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.Notifiable.startNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.Notifiable.stopNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.Notifiable", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.NotificationData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

NotificationData(entityID, savedData, priorityLevel, entity)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "entity", 
    "entityID", 
    "priorityLevel", 
    "savedData"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### comp7.notification.listeners.NotificationData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.NotificationData", 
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

### comp7.notification.listeners.NotificationData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new NotificationData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.NotificationData", 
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

### comp7.notification.listeners.NotificationData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new NotificationData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.NotificationData", 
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

### comp7.notification.listeners.NotificationData.entity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.NotificationData"
}

### comp7.notification.listeners.NotificationData.entityID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.NotificationData"
}

### comp7.notification.listeners.NotificationData.priorityLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.NotificationData"
}

### comp7.notification.listeners.NotificationData.savedData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.notification.listeners.NotificationData"
}

### comp7.notification.listeners.NotificationPriorityLevel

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

### comp7.notification.listeners.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.NotificationPriorityLevel", 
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

### comp7.notification.listeners.SimpleNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

### comp7.notification.listeners.SimpleNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.SimpleNotifier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delta"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/scheduled_notifications.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.TokensRewardsView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_TokensRewardsView__isSelectableReward", 
    "_TokensRewardsView__onOpenNextScreen", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_getMainRewardsCount", 
    "_onClose", 
    "_onLoading", 
    "_packBonuses", 
    "_setProductsData", 
    "willOpenRewardsSelection"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.rewards_screen._QuestRewardsView"
  ]
}

### comp7.notification.listeners.TokensRewardsView._TokensRewardsView__isSelectableReward

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.TokensRewardsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.TokensRewardsView._TokensRewardsView__onOpenNextScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.TokensRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.TokensRewardsView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.TokensRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.TokensRewardsView._getMainRewardsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.TokensRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.TokensRewardsView._onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.TokensRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.TokensRewardsView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.TokensRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.notification.listeners.TokensRewardsView._packBonuses

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.TokensRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.notification.listeners.TokensRewardsView._setProductsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.TokensRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.TokensRewardsView.willOpenRewardsSelection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.TokensRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.ViewStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### comp7.notification.listeners.YearlyRewardsView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_YearlyRewardsView__bonuses", 
    "_YearlyRewardsView__comp7Controller", 
    "_YearlyRewardsView__hasOfferReward", 
    "_YearlyRewardsView__hasYearlyVehicle", 
    "_YearlyRewardsView__itemsCache", 
    "_YearlyRewardsView__offersDataProvider", 
    "_YearlyRewardsView__onChangeType", 
    "_YearlyRewardsView__onOffersUpdated", 
    "_YearlyRewardsView__onOpenNextScreen", 
    "_YearlyRewardsView__onVideoStateChange", 
    "_YearlyRewardsView__onWindowAccessibilityChanged", 
    "_YearlyRewardsView__updateSeasonsResults", 
    "_YearlyRewardsView__updateYearlyVehicle", 
    "_YearlyRewardsView__willOpenRewardsSelection", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getMainRewardsCount", 
    "_onClose", 
    "_onLoading", 
    "_packBonuses", 
    "createToolTip", 
    "willOpenRewardsSelection"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.rewards_screen._BaseRewardsView"
  ]
}

### comp7.notification.listeners.YearlyRewardsView._YearlyRewardsView__onChangeType

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.YearlyRewardsView", 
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

### comp7.notification.listeners.YearlyRewardsView._YearlyRewardsView__onOffersUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.YearlyRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 550, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.YearlyRewardsView._YearlyRewardsView__onOpenNextScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.YearlyRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 557, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.YearlyRewardsView._YearlyRewardsView__onVideoStateChange

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.YearlyRewardsView", 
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

### comp7.notification.listeners.YearlyRewardsView._YearlyRewardsView__onWindowAccessibilityChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.YearlyRewardsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.YearlyRewardsView._YearlyRewardsView__updateSeasonsResults

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.YearlyRewardsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.YearlyRewardsView._YearlyRewardsView__updateYearlyVehicle

- Kind: method
- Signature: (self, model, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.YearlyRewardsView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.YearlyRewardsView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.YearlyRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 484, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.YearlyRewardsView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.YearlyRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 490, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.YearlyRewardsView._getMainRewardsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.YearlyRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.YearlyRewardsView._onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.YearlyRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 557, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.YearlyRewardsView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.YearlyRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.notification.listeners.YearlyRewardsView._packBonuses

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.YearlyRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 498, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7.notification.listeners.YearlyRewardsView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.YearlyRewardsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.YearlyRewardsView.willOpenRewardsSelection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.notification.listeners.YearlyRewardsView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7/scripts/client/comp7/gui/impl/lobby/rewards_screen.py", 
    "first_line": 437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7.notification.listeners.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### comp7.notification.listeners.hasAvailableOfferTokens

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

### comp7.notification.listeners.partial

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings._getValue (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings._readSection (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings._readUserSection (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings._setValue (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.clearCache (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.clearVersionedRules (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.completeVersionedRules (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.convert (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.getBattleHints (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.getCounters (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.getFavorites (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.getFilter (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.getFilterDefault (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.getFilterDefaults (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.getManualData (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.getNewbieHints (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.getNotificationDefault (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.getNotifications (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.getSessionSettings (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.getSettings (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.getSettingsDefault (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.getUIFlag (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.isCleanPC (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.rebindKey (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.setBattleHints (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.setCounters (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.setFavorites (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.setFilter (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.setManualData (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.setNewbieHints (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.setNotifications (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.setSessionSettings (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.setSettings (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.setUIFlag (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — DECLARES_METHOD → comp7.notification.listeners.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- comp7.notification.listeners.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.notification.listeners.BaseReminderListener — DECLARES_METHOD → comp7.notification.listeners.BaseReminderListener._cmpNotifications (Runtime class dictionary)
- comp7.notification.listeners.BaseReminderListener — DECLARES_METHOD → comp7.notification.listeners.BaseReminderListener._createDecorator (Runtime class dictionary)
- comp7.notification.listeners.BaseReminderListener — DECLARES_METHOD → comp7.notification.listeners.BaseReminderListener._createNotificationData (Runtime class dictionary)
- comp7.notification.listeners.BaseReminderListener — DECLARES_METHOD → comp7.notification.listeners.BaseReminderListener._getNotificationId (Runtime class dictionary)
- comp7.notification.listeners.BaseReminderListener — DECLARES_METHOD → comp7.notification.listeners.BaseReminderListener._getNotificationType (Runtime class dictionary)
- comp7.notification.listeners.BaseReminderListener — DECLARES_METHOD → comp7.notification.listeners.BaseReminderListener._notify (Runtime class dictionary)
- comp7.notification.listeners.BaseReminderListener — DECLARES_METHOD → comp7.notification.listeners.BaseReminderListener._notifyOrRemove (Runtime class dictionary)
- comp7.notification.listeners.BaseReminderListener — DECLARES_METHOD → comp7.notification.listeners.BaseReminderListener._removeNotification (Runtime class dictionary)
- comp7.notification.listeners.BaseReminderListener — INHERITS → notification.listeners._NotificationListener (Runtime class __bases__)
- comp7.notification.listeners.Comp7BondEquipmentDecorator — DECLARES_METHOD → comp7.notification.listeners.Comp7BondEquipmentDecorator._Comp7BondEquipmentDecorator__getButtonState (Runtime class dictionary)
- comp7.notification.listeners.Comp7BondEquipmentDecorator — DECLARES_METHOD → comp7.notification.listeners.Comp7BondEquipmentDecorator._Comp7BondEquipmentDecorator__onItemsSyncCompleted (Runtime class dictionary)
- comp7.notification.listeners.Comp7BondEquipmentDecorator — DECLARES_METHOD → comp7.notification.listeners.Comp7BondEquipmentDecorator._Comp7BondEquipmentDecorator__updateEntityButtons (Runtime class dictionary)
- comp7.notification.listeners.Comp7BondEquipmentDecorator — DECLARES_METHOD → comp7.notification.listeners.Comp7BondEquipmentDecorator._make (Runtime class dictionary)
- comp7.notification.listeners.Comp7BondEquipmentDecorator — DECLARES_METHOD → comp7.notification.listeners.Comp7BondEquipmentDecorator.clear (Runtime class dictionary)
- comp7.notification.listeners.Comp7BondEquipmentDecorator — DECLARES_METHOD → comp7.notification.listeners.Comp7BondEquipmentDecorator.getGroup (Runtime class dictionary)
- comp7.notification.listeners.Comp7BondEquipmentDecorator — DECLARES_METHOD → comp7.notification.listeners.Comp7BondEquipmentDecorator.getSavedData (Runtime class dictionary)
- comp7.notification.listeners.Comp7BondEquipmentDecorator — DECLARES_METHOD → comp7.notification.listeners.Comp7BondEquipmentDecorator.getType (Runtime class dictionary)
- comp7.notification.listeners.Comp7BondEquipmentDecorator — DECLARES_METHOD → comp7.notification.listeners.Comp7BondEquipmentDecorator.isPinned (Runtime class dictionary)
- comp7.notification.listeners.Comp7BondEquipmentDecorator — DECLARES_METHOD → comp7.notification.listeners.Comp7BondEquipmentDecorator.isShouldCountOnlyOnce (Runtime class dictionary)
- comp7.notification.listeners.Comp7BondEquipmentDecorator — INHERITS → notification.decorators.MessageDecorator (Runtime class __bases__)
- comp7.notification.listeners.Comp7OfferTokenListener — DECLARES_METHOD → comp7.notification.listeners.Comp7OfferTokenListener._Comp7OfferTokenListener__addNotifier (Runtime class dictionary)
- comp7.notification.listeners.Comp7OfferTokenListener — DECLARES_METHOD → comp7.notification.listeners.Comp7OfferTokenListener._Comp7OfferTokenListener__getTimeToStart (Runtime class dictionary)
- comp7.notification.listeners.Comp7OfferTokenListener — DECLARES_METHOD → comp7.notification.listeners.Comp7OfferTokenListener._Comp7OfferTokenListener__onComp7ConfigChanged (Runtime class dictionary)
- comp7.notification.listeners.Comp7OfferTokenListener — DECLARES_METHOD → comp7.notification.listeners.Comp7OfferTokenListener._Comp7OfferTokenListener__onTokensUpdate (Runtime class dictionary)
- comp7.notification.listeners.Comp7OfferTokenListener — DECLARES_METHOD → comp7.notification.listeners.Comp7OfferTokenListener._Comp7OfferTokenListener__onViewStatusChanged (Runtime class dictionary)
- comp7.notification.listeners.Comp7OfferTokenListener — DECLARES_METHOD → comp7.notification.listeners.Comp7OfferTokenListener._Comp7OfferTokenListener__tryNotify (Runtime class dictionary)
- comp7.notification.listeners.Comp7OfferTokenListener — DECLARES_METHOD → comp7.notification.listeners.Comp7OfferTokenListener._createDecorator (Runtime class dictionary)
- comp7.notification.listeners.Comp7OfferTokenListener — DECLARES_METHOD → comp7.notification.listeners.Comp7OfferTokenListener._createNotificationData (Runtime class dictionary)
- comp7.notification.listeners.Comp7OfferTokenListener — DECLARES_METHOD → comp7.notification.listeners.Comp7OfferTokenListener.start (Runtime class dictionary)
- comp7.notification.listeners.Comp7OfferTokenListener — DECLARES_METHOD → comp7.notification.listeners.Comp7OfferTokenListener.stop (Runtime class dictionary)
- comp7.notification.listeners.Comp7OfferTokenListener — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- comp7.notification.listeners.Comp7OfferTokenListener — INHERITS → notification.listeners.BaseReminderListener (Runtime class __bases__)
- comp7.notification.listeners.Comp7RewardsSelectionView — DECLARES_METHOD → comp7.notification.listeners.Comp7RewardsSelectionView._Comp7RewardsSelectionView__getSelectedMetaTabId (Runtime class dictionary)
- comp7.notification.listeners.Comp7RewardsSelectionView — DECLARES_METHOD → comp7.notification.listeners.Comp7RewardsSelectionView._getDefaultTab (Runtime class dictionary)
- comp7.notification.listeners.Comp7RewardsSelectionView — DECLARES_METHOD → comp7.notification.listeners.Comp7RewardsSelectionView._getRewardType (Runtime class dictionary)
- comp7.notification.listeners.Comp7RewardsSelectionView — DECLARES_METHOD → comp7.notification.listeners.Comp7RewardsSelectionView._getTypesSortKey (Runtime class dictionary)
- comp7.notification.listeners.Comp7RewardsSelectionView — DECLARES_METHOD → comp7.notification.listeners.Comp7RewardsSelectionView._processReceivedRewards (Runtime class dictionary)
- comp7.notification.listeners.Comp7RewardsSelectionView — INHERITS → gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase (Runtime class __bases__)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_METHOD → comp7.notification.listeners.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.notification.listeners.IComp7Controller — DECLARES_PROPERTY → comp7.notification.listeners.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.notification.listeners.IComp7Controller — DECLARES_PROPERTY → comp7.notification.listeners.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.notification.listeners.IComp7Controller — DECLARES_PROPERTY → comp7.notification.listeners.IComp7Controller.bans (Runtime property descriptor)
- comp7.notification.listeners.IComp7Controller — DECLARES_PROPERTY → comp7.notification.listeners.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.notification.listeners.IComp7Controller — DECLARES_PROPERTY → comp7.notification.listeners.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.notification.listeners.IComp7Controller — DECLARES_PROPERTY → comp7.notification.listeners.IComp7Controller.isElite (Runtime property descriptor)
- comp7.notification.listeners.IComp7Controller — DECLARES_PROPERTY → comp7.notification.listeners.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.notification.listeners.IComp7Controller — DECLARES_PROPERTY → comp7.notification.listeners.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.notification.listeners.IComp7Controller — DECLARES_PROPERTY → comp7.notification.listeners.IComp7Controller.progression (Runtime property descriptor)
- comp7.notification.listeners.IComp7Controller — DECLARES_PROPERTY → comp7.notification.listeners.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.notification.listeners.IComp7Controller — DECLARES_PROPERTY → comp7.notification.listeners.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.notification.listeners.IComp7Controller — DECLARES_PROPERTY → comp7.notification.listeners.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.notification.listeners.IComp7Controller — DECLARES_PROPERTY → comp7.notification.listeners.IComp7Controller.rating (Runtime property descriptor)
- comp7.notification.listeners.IComp7Controller — DECLARES_PROPERTY → comp7.notification.listeners.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.notification.listeners.IComp7Controller — DECLARES_PROPERTY → comp7.notification.listeners.IComp7Controller.subModes (Runtime property descriptor)
- comp7.notification.listeners.IComp7Controller — DECLARES_PROPERTY → comp7.notification.listeners.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.notification.listeners.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.notification.listeners.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.notification.listeners.IGuiLoader — DECLARES_METHOD → comp7.notification.listeners.IGuiLoader.fini (Runtime class dictionary)
- comp7.notification.listeners.IGuiLoader — DECLARES_METHOD → comp7.notification.listeners.IGuiLoader.init (Runtime class dictionary)
- comp7.notification.listeners.IGuiLoader — DECLARES_PROPERTY → comp7.notification.listeners.IGuiLoader.entitiesFactory (Runtime property descriptor)
- comp7.notification.listeners.IGuiLoader — DECLARES_PROPERTY → comp7.notification.listeners.IGuiLoader.formatters (Runtime property descriptor)
- comp7.notification.listeners.IGuiLoader — DECLARES_PROPERTY → comp7.notification.listeners.IGuiLoader.layoutManager (Runtime property descriptor)
- comp7.notification.listeners.IGuiLoader — DECLARES_PROPERTY → comp7.notification.listeners.IGuiLoader.resourceManager (Runtime property descriptor)
- comp7.notification.listeners.IGuiLoader — DECLARES_PROPERTY → comp7.notification.listeners.IGuiLoader.scale (Runtime property descriptor)
- comp7.notification.listeners.IGuiLoader — DECLARES_PROPERTY → comp7.notification.listeners.IGuiLoader.systemLocale (Runtime property descriptor)
- comp7.notification.listeners.IGuiLoader — DECLARES_PROPERTY → comp7.notification.listeners.IGuiLoader.tutorial (Runtime property descriptor)
- comp7.notification.listeners.IGuiLoader — DECLARES_PROPERTY → comp7.notification.listeners.IGuiLoader.uiLogger (Runtime property descriptor)
- comp7.notification.listeners.IGuiLoader — DECLARES_PROPERTY → comp7.notification.listeners.IGuiLoader.windowsManager (Runtime property descriptor)
- comp7.notification.listeners.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.notification.listeners.MessageDecorator — DECLARES_METHOD → comp7.notification.listeners.MessageDecorator._make (Runtime class dictionary)
- comp7.notification.listeners.MessageDecorator — DECLARES_METHOD → comp7.notification.listeners.MessageDecorator.getGroup (Runtime class dictionary)
- comp7.notification.listeners.MessageDecorator — DECLARES_METHOD → comp7.notification.listeners.MessageDecorator.getOrder (Runtime class dictionary)
- comp7.notification.listeners.MessageDecorator — DECLARES_METHOD → comp7.notification.listeners.MessageDecorator.getSavedData (Runtime class dictionary)
- comp7.notification.listeners.MessageDecorator — DECLARES_METHOD → comp7.notification.listeners.MessageDecorator.getType (Runtime class dictionary)
- comp7.notification.listeners.MessageDecorator — DECLARES_METHOD → comp7.notification.listeners.MessageDecorator.update (Runtime class dictionary)
- comp7.notification.listeners.MessageDecorator — INHERITS → notification.decorators._NotificationDecorator (Runtime class __bases__)
- comp7.notification.listeners.NOTIFICATION_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.notification.listeners.Notifiable — DECLARES_METHOD → comp7.notification.listeners.Notifiable.addNotificator (Runtime class dictionary)
- comp7.notification.listeners.Notifiable — DECLARES_METHOD → comp7.notification.listeners.Notifiable.addNotificators (Runtime class dictionary)
- comp7.notification.listeners.Notifiable — DECLARES_METHOD → comp7.notification.listeners.Notifiable.clearNotification (Runtime class dictionary)
- comp7.notification.listeners.Notifiable — DECLARES_METHOD → comp7.notification.listeners.Notifiable.startNotification (Runtime class dictionary)
- comp7.notification.listeners.Notifiable — DECLARES_METHOD → comp7.notification.listeners.Notifiable.stopNotification (Runtime class dictionary)
- comp7.notification.listeners.Notifiable — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.notification.listeners.NotificationData — DECLARES_METHOD → comp7.notification.listeners.NotificationData._asdict (Runtime class dictionary)
- comp7.notification.listeners.NotificationData — DECLARES_METHOD → comp7.notification.listeners.NotificationData._make (Runtime class dictionary)
- comp7.notification.listeners.NotificationData — DECLARES_METHOD → comp7.notification.listeners.NotificationData._replace (Runtime class dictionary)
- comp7.notification.listeners.NotificationData — DECLARES_PROPERTY → comp7.notification.listeners.NotificationData.entity (Runtime property descriptor)
- comp7.notification.listeners.NotificationData — DECLARES_PROPERTY → comp7.notification.listeners.NotificationData.entityID (Runtime property descriptor)
- comp7.notification.listeners.NotificationData — DECLARES_PROPERTY → comp7.notification.listeners.NotificationData.priorityLevel (Runtime property descriptor)
- comp7.notification.listeners.NotificationData — DECLARES_PROPERTY → comp7.notification.listeners.NotificationData.savedData (Runtime property descriptor)
- comp7.notification.listeners.NotificationData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- comp7.notification.listeners.NotificationPriorityLevel — DECLARES_METHOD → comp7.notification.listeners.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- comp7.notification.listeners.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.notification.listeners.SimpleNotifier — DECLARES_METHOD → comp7.notification.listeners.SimpleNotifier._getNextNotificationDelta (Runtime class dictionary)
- comp7.notification.listeners.SimpleNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- comp7.notification.listeners.TokensRewardsView — DECLARES_METHOD → comp7.notification.listeners.TokensRewardsView._TokensRewardsView__isSelectableReward (Runtime class dictionary)
- comp7.notification.listeners.TokensRewardsView — DECLARES_METHOD → comp7.notification.listeners.TokensRewardsView._TokensRewardsView__onOpenNextScreen (Runtime class dictionary)
- comp7.notification.listeners.TokensRewardsView — DECLARES_METHOD → comp7.notification.listeners.TokensRewardsView._getEvents (Runtime class dictionary)
- comp7.notification.listeners.TokensRewardsView — DECLARES_METHOD → comp7.notification.listeners.TokensRewardsView._getMainRewardsCount (Runtime class dictionary)
- comp7.notification.listeners.TokensRewardsView — DECLARES_METHOD → comp7.notification.listeners.TokensRewardsView._onClose (Runtime class dictionary)
- comp7.notification.listeners.TokensRewardsView — DECLARES_METHOD → comp7.notification.listeners.TokensRewardsView._onLoading (Runtime class dictionary)
- comp7.notification.listeners.TokensRewardsView — DECLARES_METHOD → comp7.notification.listeners.TokensRewardsView._packBonuses (Runtime class dictionary)
- comp7.notification.listeners.TokensRewardsView — DECLARES_METHOD → comp7.notification.listeners.TokensRewardsView._setProductsData (Runtime class dictionary)
- comp7.notification.listeners.TokensRewardsView — DECLARES_METHOD → comp7.notification.listeners.TokensRewardsView.willOpenRewardsSelection (Runtime class dictionary)
- comp7.notification.listeners.TokensRewardsView — INHERITS → comp7.gui.impl.lobby.rewards_screen._QuestRewardsView (Runtime class __bases__)
- comp7.notification.listeners.ViewStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.notification.listeners.YearlyRewardsView — DECLARES_METHOD → comp7.notification.listeners.YearlyRewardsView._YearlyRewardsView__onChangeType (Runtime class dictionary)
- comp7.notification.listeners.YearlyRewardsView — DECLARES_METHOD → comp7.notification.listeners.YearlyRewardsView._YearlyRewardsView__onOffersUpdated (Runtime class dictionary)
- comp7.notification.listeners.YearlyRewardsView — DECLARES_METHOD → comp7.notification.listeners.YearlyRewardsView._YearlyRewardsView__onOpenNextScreen (Runtime class dictionary)
- comp7.notification.listeners.YearlyRewardsView — DECLARES_METHOD → comp7.notification.listeners.YearlyRewardsView._YearlyRewardsView__onVideoStateChange (Runtime class dictionary)
- comp7.notification.listeners.YearlyRewardsView — DECLARES_METHOD → comp7.notification.listeners.YearlyRewardsView._YearlyRewardsView__onWindowAccessibilityChanged (Runtime class dictionary)
- comp7.notification.listeners.YearlyRewardsView — DECLARES_METHOD → comp7.notification.listeners.YearlyRewardsView._YearlyRewardsView__updateSeasonsResults (Runtime class dictionary)
- comp7.notification.listeners.YearlyRewardsView — DECLARES_METHOD → comp7.notification.listeners.YearlyRewardsView._YearlyRewardsView__updateYearlyVehicle (Runtime class dictionary)
- comp7.notification.listeners.YearlyRewardsView — DECLARES_METHOD → comp7.notification.listeners.YearlyRewardsView._finalize (Runtime class dictionary)
- comp7.notification.listeners.YearlyRewardsView — DECLARES_METHOD → comp7.notification.listeners.YearlyRewardsView._getEvents (Runtime class dictionary)
- comp7.notification.listeners.YearlyRewardsView — DECLARES_METHOD → comp7.notification.listeners.YearlyRewardsView._getMainRewardsCount (Runtime class dictionary)
- comp7.notification.listeners.YearlyRewardsView — DECLARES_METHOD → comp7.notification.listeners.YearlyRewardsView._onClose (Runtime class dictionary)
- comp7.notification.listeners.YearlyRewardsView — DECLARES_METHOD → comp7.notification.listeners.YearlyRewardsView._onLoading (Runtime class dictionary)
- comp7.notification.listeners.YearlyRewardsView — DECLARES_METHOD → comp7.notification.listeners.YearlyRewardsView._packBonuses (Runtime class dictionary)
- comp7.notification.listeners.YearlyRewardsView — DECLARES_METHOD → comp7.notification.listeners.YearlyRewardsView.createToolTip (Runtime class dictionary)
- comp7.notification.listeners.YearlyRewardsView — DECLARES_METHOD → comp7.notification.listeners.YearlyRewardsView.willOpenRewardsSelection (Runtime class dictionary)
- comp7.notification.listeners.YearlyRewardsView — INHERITS → comp7.gui.impl.lobby.rewards_screen._BaseRewardsView (Runtime class __bases__)
- comp7.notification.listeners.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.notification.listeners — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- comp7.notification.listeners — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- comp7.notification.listeners — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7.notification.listeners — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:58:18Z | runtime_introspection | Read-only REPL inventory: 226 symbols and 225 relationships.
