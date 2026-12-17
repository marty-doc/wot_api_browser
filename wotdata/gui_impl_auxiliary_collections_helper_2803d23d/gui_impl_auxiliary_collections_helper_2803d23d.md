# gui.impl.auxiliary.collections_helper runtime API

- Module: gui.impl.auxiliary.collections_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:50Z
- Symbols: 156
- Resources: 0

## Runtime symbols

### gui.impl.auxiliary.collections_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "AccountSettings", 
    "BACKPORT_TOOLTIP_CONTENT_ID", 
    "BaseBonusUIPacker", 
    "BattlePassCoinBonusPacker", 
    "BonusUIPacker", 
    "COLLECTION_ITEM_BONUS_NAME", 
    "CollectionItemBonusPacker", 
    "Currency", 
    "CurrencyBonusUIPacker", 
    "CustomizationBonusUIPacker", 
    "CustomizationsBonusPacker", 
    "ICollectionsSystemController", 
    "IS_BATTLE_PASS_COLLECTION_SEEN", 
    "R", 
    "RECRUIT_TMAN_TOKEN_PREFIX", 
    "RewardModel", 
    "SimpleBonusUIPacker", 
    "TOOLTIPS_CONSTANTS", 
    "TmanTemplateBonusPacker", 
    "TooltipData", 
    "absolute_import", 
    "backport", 
    "fillCollectionModel", 
    "getCollectionsBonusPacker", 
    "getDefaultBonusPackersMap", 
    "getItemName", 
    "getItemResKey", 
    "getRecruitInfo", 
    "replace_none_kwargs", 
    "typing"
  ]
}

### gui.impl.auxiliary.collections_helper.AccountSettings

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

### gui.impl.auxiliary.collections_helper.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.AccountSettings", 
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

### gui.impl.auxiliary.collections_helper.BACKPORT_TOOLTIP_CONTENT_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.auxiliary.collections_helper.BaseBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_BaseBonusUIPacker__collections", 
    "_getContentId", 
    "_getToolTip", 
    "_isCollectionItem", 
    "_pack", 
    "_packCommon", 
    "asyncGetToolTip", 
    "asyncPack", 
    "getContentId", 
    "getToolTip", 
    "isAsync", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.auxiliary.collections_helper.BaseBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.BaseBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.BaseBonusUIPacker._isCollectionItem

- Kind: method
- Signature: (cls, collectionItemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "collectionItemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.BaseBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.BaseBonusUIPacker._packCommon

- Kind: method
- Signature: (cls, bonus, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.BaseBonusUIPacker.asyncGetToolTip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonus", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.BaseBonusUIPacker.asyncPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bonus", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.BaseBonusUIPacker.getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.BaseBonusUIPacker.getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.BaseBonusUIPacker.isAsync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.BaseBonusUIPacker.pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.BaseBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.BattlePassCoinBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getContentId", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.impl.auxiliary.collections_helper.CurrencyBonusUIPacker"
  ]
}

### gui.impl.auxiliary.collections_helper.BattlePassCoinBonusPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.BattlePassCoinBonusPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/collections_helper.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.BattlePassCoinBonusPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.BattlePassCoinBonusPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "label"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/collections_helper.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.BonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getBonusPacker", 
    "getContentId", 
    "getPackers", 
    "getToolTip", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.auxiliary.collections_helper.BonusUIPacker._getBonusPacker

- Kind: method
- Signature: (self, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.BonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.BonusUIPacker.getContentId

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.BonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.BonusUIPacker.getPackers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.BonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.BonusUIPacker.getToolTip

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.BonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.BonusUIPacker.pack

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.BonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.COLLECTION_ITEM_BONUS_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.auxiliary.collections_helper.CollectionItemBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getBonusModel", 
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

### gui.impl.auxiliary.collections_helper.CollectionItemBonusPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.CollectionItemBonusPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/collections_helper.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.CollectionItemBonusPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.CollectionItemBonusPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/collections_helper.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.CollectionItemBonusPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.CollectionItemBonusPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/collections_helper.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.CollectionItemBonusPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.CollectionItemBonusPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/collections_helper.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.CollectionItemBonusPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.CollectionItemBonusPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "label"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/collections_helper.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.Currency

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

### gui.impl.auxiliary.collections_helper.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.Currency", 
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

### gui.impl.auxiliary.collections_helper.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.Currency", 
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

### gui.impl.auxiliary.collections_helper.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.Currency", 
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

### gui.impl.auxiliary.collections_helper.CurrencyBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

### gui.impl.auxiliary.collections_helper.CurrencyBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.CurrencyBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "label"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/collections_helper.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getBonusModel", 
    "_getContentId", 
    "_getToolTip", 
    "_getToolTipData", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 828, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 832, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker._getToolTipData

- Kind: method
- Signature: (cls, itemCustomization)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "itemCustomization"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 843, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "item", 
      "label"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 819, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.CustomizationsBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_3D_STYLE_ICON_NAME", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.CustomizationBonusUIPacker"
  ]
}

### gui.impl.auxiliary.collections_helper.CustomizationsBonusPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.CustomizationsBonusPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "item", 
      "label"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/collections_helper.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.ICollectionsSystemController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "cache", 
    "getCollection", 
    "getCollectionByName", 
    "getCollectionIDs", 
    "getCollectionItem", 
    "getCollections", 
    "getLinkedCollections", 
    "getMaxItemCount", 
    "getMaxProgressItemCount", 
    "getNewCollectionItemCount", 
    "getNewLinkedCollectionsItemCount", 
    "getReceivedItemCount", 
    "getReceivedProgressItemCount", 
    "isCollectionCompleted", 
    "isEnabled", 
    "isItemReceived", 
    "isRelatedEventActive", 
    "isRewardReceived", 
    "onAvailabilityChanged", 
    "onBalanceUpdated", 
    "onServerSettingsChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.auxiliary.collections_helper.ICollectionsSystemController.cache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.collections_helper.ICollectionsSystemController"
}

### gui.impl.auxiliary.collections_helper.ICollectionsSystemController.getCollection

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4567, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.ICollectionsSystemController.getCollectionByName

- Kind: method
- Signature: (self, collectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.ICollectionsSystemController.getCollectionIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4583, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.ICollectionsSystemController.getCollectionItem

- Kind: method
- Signature: (self, collectionId, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "collectionId", 
      "itemId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4587, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.ICollectionsSystemController.getCollections

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "reverseSort"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.ICollectionsSystemController.getLinkedCollections

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.ICollectionsSystemController.getMaxItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4607, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.ICollectionsSystemController.getMaxProgressItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4611, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.ICollectionsSystemController.getNewCollectionItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.ICollectionsSystemController.getNewLinkedCollectionsItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4591, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.ICollectionsSystemController.getReceivedItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4599, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.ICollectionsSystemController.getReceivedProgressItemCount

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.ICollectionsSystemController.isCollectionCompleted

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.ICollectionsSystemController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.ICollectionsSystemController.isItemReceived

- Kind: method
- Signature: (self, collectionId, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "collectionId", 
      "itemId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.ICollectionsSystemController.isRelatedEventActive

- Kind: method
- Signature: (self, collectionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collectionId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.ICollectionsSystemController.isRewardReceived

- Kind: method
- Signature: (self, collectionId, requiredCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.ICollectionsSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "collectionId", 
      "requiredCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.IS_BATTLE_PASS_COLLECTION_SEEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.auxiliary.collections_helper.RECRUIT_TMAN_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.impl.auxiliary.collections_helper.RewardModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getIcon", 
    "getItem", 
    "getUserName", 
    "setIcon", 
    "setItem", 
    "setUserName"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.item_bonus_model.ItemBonusModel"
  ]
}

### gui.impl.auxiliary.collections_helper.RewardModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.RewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/collection/reward_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.RewardModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.RewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/collection/reward_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.RewardModel.getItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.RewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/collection/reward_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.RewardModel.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.RewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/collection/reward_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.RewardModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.RewardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/collection/reward_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.RewardModel.setItem

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.RewardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/collection/reward_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.RewardModel.setUserName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.RewardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/collection/reward_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.SimpleBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getBonusModel", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.impl.auxiliary.collections_helper.SimpleBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.SimpleBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.SimpleBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.SimpleBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.SimpleBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.SimpleBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "label"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.TOOLTIPS_CONSTANTS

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

### gui.impl.auxiliary.collections_helper.TmanTemplateBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_TmanTemplateBonusPacker__packTmanTemplateToken", 
    "_getContentId", 
    "_getToolTip", 
    "_pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.impl.auxiliary.collections_helper.TmanTemplateBonusPacker._TmanTemplateBonusPacker__packTmanTemplateToken

- Kind: method
- Signature: (cls, tokenID, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.TmanTemplateBonusPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "tokenID", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/collections_helper.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.TmanTemplateBonusPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.TmanTemplateBonusPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/collections_helper.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.TmanTemplateBonusPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.TmanTemplateBonusPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/collections_helper.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.TmanTemplateBonusPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.TmanTemplateBonusPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/auxiliary/collections_helper.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.TooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TooltipData(tooltip, isSpecial, specialAlias, specialArgs, isWulfTooltip)

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isSpecial", 
    "isWulfTooltip", 
    "specialAlias", 
    "specialArgs", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.auxiliary.collections_helper.TooltipData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.TooltipData", 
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

### gui.impl.auxiliary.collections_helper.TooltipData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TooltipData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.TooltipData", 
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

### gui.impl.auxiliary.collections_helper.TooltipData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TooltipData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.auxiliary.collections_helper.TooltipData", 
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

### gui.impl.auxiliary.collections_helper.TooltipData.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.collections_helper.TooltipData"
}

### gui.impl.auxiliary.collections_helper.TooltipData.isWulfTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.collections_helper.TooltipData"
}

### gui.impl.auxiliary.collections_helper.TooltipData.specialAlias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.collections_helper.TooltipData"
}

### gui.impl.auxiliary.collections_helper.TooltipData.specialArgs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.collections_helper.TooltipData"
}

### gui.impl.auxiliary.collections_helper.TooltipData.tooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.auxiliary.collections_helper.TooltipData"
}

### gui.impl.auxiliary.collections_helper.fillCollectionModel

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

### gui.impl.auxiliary.collections_helper.getCollectionsBonusPacker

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
    "filename": "scripts/client/gui/impl/auxiliary/collections_helper.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.getDefaultBonusPackersMap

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
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.getItemName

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

### gui.impl.auxiliary.collections_helper.getItemResKey

- Kind: function
- Signature: (collectionId, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "collectionId", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/collection/collections_helpers.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.getRecruitInfo

- Kind: function
- Signature: (recruitID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "recruitID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/recruit_helper.py", 
    "first_line": 552, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.auxiliary.collections_helper.replace_none_kwargs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings.convert (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.auxiliary.collections_helper.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.BaseBonusUIPacker._getContentId (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.BaseBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.BaseBonusUIPacker._isCollectionItem (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.BaseBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.BaseBonusUIPacker._packCommon (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.BaseBonusUIPacker.asyncGetToolTip (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.BaseBonusUIPacker.asyncPack (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.BaseBonusUIPacker.getContentId (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.BaseBonusUIPacker.getToolTip (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.BaseBonusUIPacker.isAsync (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.BaseBonusUIPacker — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.BaseBonusUIPacker.pack (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.BaseBonusUIPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.auxiliary.collections_helper.BattlePassCoinBonusPacker — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.BattlePassCoinBonusPacker._getContentId (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.BattlePassCoinBonusPacker — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.BattlePassCoinBonusPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.BattlePassCoinBonusPacker — INHERITS → gui.impl.auxiliary.collections_helper.CurrencyBonusUIPacker (Runtime class __bases__)
- gui.impl.auxiliary.collections_helper.BonusUIPacker — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.BonusUIPacker._getBonusPacker (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.BonusUIPacker — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.BonusUIPacker.getContentId (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.BonusUIPacker — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.BonusUIPacker.getPackers (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.BonusUIPacker — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.BonusUIPacker.getToolTip (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.BonusUIPacker — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.BonusUIPacker.pack (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.BonusUIPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.auxiliary.collections_helper.CollectionItemBonusPacker — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.CollectionItemBonusPacker._getBonusModel (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.CollectionItemBonusPacker — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.CollectionItemBonusPacker._getContentId (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.CollectionItemBonusPacker — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.CollectionItemBonusPacker._getToolTip (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.CollectionItemBonusPacker — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.CollectionItemBonusPacker._pack (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.CollectionItemBonusPacker — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.CollectionItemBonusPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.CollectionItemBonusPacker — INHERITS → gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- gui.impl.auxiliary.collections_helper.CurrencyBonusUIPacker — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.CurrencyBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.CurrencyBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- gui.impl.auxiliary.collections_helper.Currency — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.Currency.convertExternal (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.Currency — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.Currency — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker._getContentId (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker._getToolTipData (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.CustomizationBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.auxiliary.collections_helper.CustomizationsBonusPacker — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.CustomizationsBonusPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.CustomizationsBonusPacker — INHERITS → gui.shared.missions.packers.bonus.CustomizationBonusUIPacker (Runtime class __bases__)
- gui.impl.auxiliary.collections_helper.ICollectionsSystemController — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.ICollectionsSystemController.getCollection (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.ICollectionsSystemController — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.ICollectionsSystemController.getCollectionByName (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.ICollectionsSystemController — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.ICollectionsSystemController.getCollectionIDs (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.ICollectionsSystemController — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.ICollectionsSystemController.getCollectionItem (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.ICollectionsSystemController — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.ICollectionsSystemController.getCollections (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.ICollectionsSystemController — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.ICollectionsSystemController.getLinkedCollections (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.ICollectionsSystemController — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.ICollectionsSystemController.getMaxItemCount (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.ICollectionsSystemController — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.ICollectionsSystemController.getMaxProgressItemCount (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.ICollectionsSystemController — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.ICollectionsSystemController.getNewCollectionItemCount (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.ICollectionsSystemController — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.ICollectionsSystemController.getNewLinkedCollectionsItemCount (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.ICollectionsSystemController — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.ICollectionsSystemController.getReceivedItemCount (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.ICollectionsSystemController — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.ICollectionsSystemController.getReceivedProgressItemCount (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.ICollectionsSystemController — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.ICollectionsSystemController.isCollectionCompleted (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.ICollectionsSystemController — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.ICollectionsSystemController.isEnabled (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.ICollectionsSystemController — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.ICollectionsSystemController.isItemReceived (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.ICollectionsSystemController — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.ICollectionsSystemController.isRelatedEventActive (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.ICollectionsSystemController — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.ICollectionsSystemController.isRewardReceived (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.ICollectionsSystemController — DECLARES_PROPERTY → gui.impl.auxiliary.collections_helper.ICollectionsSystemController.cache (Runtime property descriptor)
- gui.impl.auxiliary.collections_helper.ICollectionsSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.auxiliary.collections_helper.RewardModel — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.RewardModel._initialize (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.RewardModel — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.RewardModel.getIcon (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.RewardModel — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.RewardModel.getItem (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.RewardModel — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.RewardModel.getUserName (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.RewardModel — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.RewardModel.setIcon (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.RewardModel — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.RewardModel.setItem (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.RewardModel — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.RewardModel.setUserName (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.RewardModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.item_bonus_model.ItemBonusModel (Runtime class __bases__)
- gui.impl.auxiliary.collections_helper.SimpleBonusUIPacker — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.SimpleBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.SimpleBonusUIPacker — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.SimpleBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.SimpleBonusUIPacker — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.SimpleBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.SimpleBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.auxiliary.collections_helper.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.auxiliary.collections_helper.TmanTemplateBonusPacker — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.TmanTemplateBonusPacker._TmanTemplateBonusPacker__packTmanTemplateToken (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.TmanTemplateBonusPacker — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.TmanTemplateBonusPacker._getContentId (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.TmanTemplateBonusPacker — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.TmanTemplateBonusPacker._getToolTip (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.TmanTemplateBonusPacker — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.TmanTemplateBonusPacker._pack (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.TmanTemplateBonusPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.auxiliary.collections_helper.TooltipData — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.TooltipData._asdict (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.TooltipData — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.TooltipData._make (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.TooltipData — DECLARES_METHOD → gui.impl.auxiliary.collections_helper.TooltipData._replace (Runtime class dictionary)
- gui.impl.auxiliary.collections_helper.TooltipData — DECLARES_PROPERTY → gui.impl.auxiliary.collections_helper.TooltipData.isSpecial (Runtime property descriptor)
- gui.impl.auxiliary.collections_helper.TooltipData — DECLARES_PROPERTY → gui.impl.auxiliary.collections_helper.TooltipData.isWulfTooltip (Runtime property descriptor)
- gui.impl.auxiliary.collections_helper.TooltipData — DECLARES_PROPERTY → gui.impl.auxiliary.collections_helper.TooltipData.specialAlias (Runtime property descriptor)
- gui.impl.auxiliary.collections_helper.TooltipData — DECLARES_PROPERTY → gui.impl.auxiliary.collections_helper.TooltipData.specialArgs (Runtime property descriptor)
- gui.impl.auxiliary.collections_helper.TooltipData — DECLARES_PROPERTY → gui.impl.auxiliary.collections_helper.TooltipData.tooltip (Runtime property descriptor)
- gui.impl.auxiliary.collections_helper.TooltipData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.auxiliary.collections_helper.replace_none_kwargs — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.auxiliary.collections_helper — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.auxiliary.collections_helper — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:50Z | runtime_introspection | Read-only REPL inventory: 156 symbols and 147 relationships.
