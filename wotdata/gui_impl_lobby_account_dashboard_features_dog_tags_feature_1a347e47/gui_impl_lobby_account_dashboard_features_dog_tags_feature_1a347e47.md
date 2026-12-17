# gui.impl.lobby.account_dashboard.features.dog_tags_feature runtime API

- Module: gui.impl.lobby.account_dashboard.features.dog_tags_feature
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:18:10Z
- Symbols: 185
- Resources: 0

## Runtime symbols

### gui.impl.lobby.account_dashboard.features.dog_tags_feature

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "AccountSettings", 
    "AnimatedDogTagComposer", 
    "BigWorld", 
    "DOG_TAGS", 
    "DOG_TAGS_CONFIG", 
    "DogTagComposerLobby", 
    "DogTagsEvent", 
    "DogTagsFeature", 
    "DogTagsModel", 
    "EVENT_BUS_SCOPE", 
    "FeatureItem", 
    "IGameSessionController", 
    "ILimitedUIController", 
    "ILobbyContext", 
    "LUI_RULES", 
    "dependency", 
    "g_eventBus", 
    "replaceNoneKwargsModel", 
    "showAnimatedDogTags", 
    "showDogTags"
  ]
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings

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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_fillItemsArray", 
    "fillAnimatedDogTags", 
    "fillEntryPoint", 
    "fillModel", 
    "fillRequiredAchievement", 
    "getInitialIndex", 
    "getSelectedDogTag"
  ], 
  "bases": [
    "gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby"
  ]
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer._fillItemsArray

- Kind: method
- Signature: (self, itemsArray, components, unlockedIds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemsArray", 
      "components", 
      "unlockedIds"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/animated_dog_tag_composer.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer.fillAnimatedDogTags

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "viewModel", 
      "backgroundId", 
      "engravingId"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0", 
      "0"
    ], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/animated_dog_tag_composer.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer.fillEntryPoint

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/animated_dog_tag_composer.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer.fillModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "dogtag", 
      "isUnlocked"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/animated_dog_tag_composer.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer.fillRequiredAchievement

- Kind: method
- Signature: (self, model, unlockKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "unlockKey"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/animated_dog_tag_composer.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer.getInitialIndex

- Kind: method
- Signature: (self, itemsArray, backgroundId, engravingId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemsArray", 
      "backgroundId", 
      "engravingId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/animated_dog_tag_composer.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer.getSelectedDogTag

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanProfile"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/animated_dog_tag_composer.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DOG_TAGS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DOG_TAGS_CONFIG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_DogTagComposerLobby__getComponentProgress", 
    "_DogTagComposerLobby__getUnlockThresholdForGrade", 
    "_createSection", 
    "_fillComponentModel", 
    "_fillItems", 
    "_fillSectionArray", 
    "_getCorrespondingCompModel", 
    "_getDossier", 
    "_getSortedKeys", 
    "_getVisibleComponents", 
    "_limitedUIController", 
    "fillEntryPoint", 
    "fillGrid", 
    "fillModel", 
    "getSelectedDogTag", 
    "isDogTagEquipped", 
    "lobbyContext", 
    "updateComponentModel"
  ], 
  "bases": [
    "gui.dog_tag_composer.DogTagComposerClient"
  ]
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby._DogTagComposerLobby__getComponentProgress

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tag_composer.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby._DogTagComposerLobby__getUnlockThresholdForGrade

- Kind: method
- Signature: (compId, grade)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "compId", 
      "grade"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tag_composer.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby._createSection

- Kind: method
- Signature: (self, components, unlockedIds, sectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "components", 
      "unlockedIds", 
      "sectionName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tag_composer.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby._fillComponentModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "componentDef", 
      "model", 
      "isUnlocked"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tag_composer.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby._fillItems

- Kind: method
- Signature: (self, components, itemsArray, unlocked)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "components", 
      "itemsArray", 
      "unlocked"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tag_composer.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby._fillSectionArray

- Kind: method
- Signature: (self, section, components, unlockedComponents, sectionType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "section", 
      "components", 
      "unlockedComponents", 
      "sectionType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tag_composer.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby._getCorrespondingCompModel

- Kind: method
- Signature: (viewModel, comp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "viewModel", 
      "comp"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tag_composer.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby._getDossier

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby._getSortedKeys

- Kind: method
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tag_composer.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby._getVisibleComponents

- Kind: method
- Signature: (unlockedComponents)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "unlockedComponents"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tag_composer.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby.fillEntryPoint

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tag_composer.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby.fillGrid

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "viewModel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tag_composer.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby.fillModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "model", 
      "dogtag", 
      "isUnlocked"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tag_composer.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby.getSelectedDogTag

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanProfile"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tag_composer.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby.isDogTagEquipped

- Kind: method
- Signature: (self, dogTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dogTag"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tag_composer.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby.updateComponentModel

- Kind: method
- Signature: (self, viewModel, compId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewModel", 
      "compId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/dog_tags/dog_tag_composer.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "COUNTERS_UPDATED"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_DogTagsFeature__gameSession", 
    "_DogTagsFeature__limitedUIController", 
    "_DogTagsFeature__lobbyContext", 
    "_DogTagsFeature__onAccountSettingsChanging", 
    "_DogTagsFeature__onAnimatedDogTagClick", 
    "_DogTagsFeature__onCountersUpdated", 
    "_DogTagsFeature__onCustomizableDogTagClick", 
    "_DogTagsFeature__onDogTagDataChanged", 
    "_DogTagsFeature__onLuiRuleDogTagCompleted", 
    "_DogTagsFeature__onServerSettingsChanged", 
    "_DogTagsFeature__updateModel", 
    "_DogTagsFeature__updatePrem", 
    "_animatedComposer", 
    "_customizableComposer", 
    "_dtHelper", 
    "_fillModel", 
    "finalize", 
    "initialize"
  ], 
  "bases": [
    "gui.impl.lobby.account_dashboard.features.base.FeatureItem"
  ]
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature._DogTagsFeature__onAccountSettingsChanging

- Kind: method
- Signature: (self, key, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/dog_tags_feature.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature._DogTagsFeature__onAnimatedDogTagClick

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/dog_tags_feature.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature._DogTagsFeature__onCountersUpdated

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/dog_tags_feature.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature._DogTagsFeature__onCustomizableDogTagClick

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/dog_tags_feature.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature._DogTagsFeature__onDogTagDataChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/dog_tags_feature.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature._DogTagsFeature__onLuiRuleDogTagCompleted

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/dog_tags_feature.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature._DogTagsFeature__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/dog_tags_feature.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature._DogTagsFeature__updateModel

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature._DogTagsFeature__updatePrem

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/dog_tags_feature.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature._fillModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/dog_tags_feature.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/dog_tags_feature.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/dog_tags_feature.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "animatedDogTag", 
    "customizableDogTag", 
    "getAnimatedDogTagType", 
    "getCustomizableDogTagType", 
    "getIsEnabled", 
    "setIsEnabled"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/account_dashboard/dog_tags_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel.animatedDogTag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel"
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel.customizableDogTag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel"
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel.getAnimatedDogTagType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/account_dashboard/dog_tags_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel.getCustomizableDogTagType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/account_dashboard/dog_tags_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel.getIsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/account_dashboard/dog_tags_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel.setIsEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/account_dashboard/dog_tags_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.EVENT_BUS_SCOPE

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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_fillModel", 
    "createPopOverContent", 
    "createToolTipContent", 
    "fill", 
    "finalize", 
    "getViewModel", 
    "initialize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem._fillModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/base.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/base.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/base.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem.fill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/base.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/base.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem.getViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/base.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/account_dashboard/features/base.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "battlesCount", 
    "getCurfewBlockTime", 
    "getDailyPlayTimeLeft", 
    "getKickAtTime", 
    "getParentControlNotificationMeta", 
    "getWeeklyPlayTimeLeft", 
    "incBattlesCounter", 
    "isAdult", 
    "isNonFriendPrivateMessagesForbidden", 
    "isParentControlActive", 
    "isParentControlEnabled", 
    "isPlayTimeBlock", 
    "isPrivateMessagesForbidden", 
    "isSessionStartedThisDay", 
    "lastBanMsg", 
    "onClientNotify", 
    "onNewDayNotify", 
    "onNotifyTimeTillKick", 
    "onParentControlNotify", 
    "onPremiumNotify", 
    "onPremiumTypeChanged", 
    "onTimeTillBan", 
    "privateMessagesRestrictionReason", 
    "sessionDuration", 
    "sessionStartedAt"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.battlesCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController"
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.getCurfewBlockTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.getDailyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.getKickAtTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.getParentControlNotificationMeta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.getWeeklyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.incBattlesCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.isAdult

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController"
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.isNonFriendPrivateMessagesForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController"
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.isParentControlActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController"
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.isParentControlEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController"
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.isPlayTimeBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController"
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.isPrivateMessagesForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController"
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.isSessionStartedThisDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.lastBanMsg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController"
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.privateMessagesRestrictionReason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController"
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.sessionDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController"
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.sessionStartedAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController"
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "completeAllRules", 
    "completeAllRulesByTypes", 
    "completeRule", 
    "configVersion", 
    "isEnabled", 
    "isInited", 
    "isRuleCompleted", 
    "isUserSettingsMayShow", 
    "onConfigChanged", 
    "onStateChanged", 
    "onVersionUpdated", 
    "startObserve", 
    "startObserves", 
    "stopObserve", 
    "stopObserves", 
    "version"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.completeAllRules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4850, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.completeAllRulesByTypes

- Kind: method
- Signature: (self, ruleTypes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleTypes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.completeRule

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4846, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.configVersion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController"
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController"
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.isInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController"
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.isRuleCompleted

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ruleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4842, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.isUserSettingsMayShow

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController"
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.startObserve

- Kind: method
- Signature: (self, ruleID, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ruleID", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.startObserves

- Kind: method
- Signature: (self, ruleIDs, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ruleIDs", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4861, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.stopObserve

- Kind: method
- Signature: (self, ruleID, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ruleID", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.stopObserves

- Kind: method
- Signature: (self, ruleIDs, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ruleIDs", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4869, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.version

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController"
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext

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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext", 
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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.replaceNoneKwargsModel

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

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.showAnimatedDogTags

- Kind: function
- Signature: (initBackgroundId=0, initEngravingId=0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "initBackgroundId", 
      "initEngravingId"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "0"
    ], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.account_dashboard.features.dog_tags_feature.showDogTags

- Kind: function
- Signature: (compID=-1, makeTopView=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "compID", 
      "makeTopView"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1", 
      "True"
    ], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 585, 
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

- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer._fillItemsArray (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer.fillAnimatedDogTags (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer.fillEntryPoint (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer.fillModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer.fillRequiredAchievement (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer.getInitialIndex (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer.getSelectedDogTag (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.AnimatedDogTagComposer — INHERITS → gui.impl.lobby.dog_tags.dog_tag_composer.DogTagComposerLobby (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby._DogTagComposerLobby__getComponentProgress (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby._DogTagComposerLobby__getUnlockThresholdForGrade (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby._createSection (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby._fillComponentModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby._fillItems (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby._fillSectionArray (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby._getCorrespondingCompModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby._getDossier (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby._getSortedKeys (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby._getVisibleComponents (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby.fillEntryPoint (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby.fillGrid (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby.fillModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby.getSelectedDogTag (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby.isDogTagEquipped (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby.updateComponentModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagComposerLobby — INHERITS → gui.dog_tag_composer.DogTagComposerClient (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature._DogTagsFeature__onAccountSettingsChanging (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature._DogTagsFeature__onAnimatedDogTagClick (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature._DogTagsFeature__onCountersUpdated (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature._DogTagsFeature__onCustomizableDogTagClick (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature._DogTagsFeature__onDogTagDataChanged (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature._DogTagsFeature__onLuiRuleDogTagCompleted (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature._DogTagsFeature__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature._DogTagsFeature__updateModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature._DogTagsFeature__updatePrem (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature._fillModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature.finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature.initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsFeature — INHERITS → gui.impl.lobby.account_dashboard.features.base.FeatureItem (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel._initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel.getAnimatedDogTagType (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel.getCustomizableDogTagType (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel.getIsEnabled (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel.setIsEnabled (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel.animatedDogTag (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel.customizableDogTag (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.DogTagsModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem._fillModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem.fill (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem.finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem.getViewModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem.initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.FeatureItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.getCurfewBlockTime (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.getKickAtTime (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.incBattlesCounter (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.battlesCount (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.isAdult (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.isParentControlActive (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.isParentControlEnabled (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.isPlayTimeBlock (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.lastBanMsg (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.sessionDuration (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController.sessionStartedAt (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.IGameSessionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.completeAllRules (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.completeAllRulesByTypes (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.completeRule (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.isRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.startObserve (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.startObserves (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.stopObserve (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.stopObserves (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.configVersion (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.isEnabled (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.isInited (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.isUserSettingsMayShow (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController.version (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILimitedUIController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.impl.lobby.account_dashboard.features.dog_tags_feature — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:18:10Z | runtime_introspection | Read-only REPL inventory: 185 symbols and 181 relationships.
