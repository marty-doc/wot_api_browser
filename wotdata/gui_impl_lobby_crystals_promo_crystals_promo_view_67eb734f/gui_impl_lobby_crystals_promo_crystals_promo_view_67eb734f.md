# gui.impl.lobby.crystals_promo.crystals_promo_view runtime API

- Module: gui.impl.lobby.crystals_promo.crystals_promo_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:15Z
- Symbols: 197
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crystals_promo.crystals_promo_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "AccountSettings", 
    "BattleTypeModel", 
    "BattleTypesEnum", 
    "CRYSTALS_INFO_SHOWN", 
    "ConditionModel", 
    "CrystalsPromoView", 
    "CrystalsPromoViewModel", 
    "IAppLoader", 
    "ILobbyContext", 
    "IS_CHINA", 
    "Origin", 
    "R", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "_DEFAULT_EQUIPMENT_PRICE", 
    "_DEFAULT_INSTRUCTION_PRICE", 
    "_DEFAULT_LEVEL", 
    "_DEFAULT_VEHICLE_DESCR", 
    "_DEFAULT_VEHICLE_PRICE", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "findFirst", 
    "getBonsDevicesUrl", 
    "getBonsInstructionsUrl", 
    "getBonsVehiclesUrl", 
    "getIntegralFormat", 
    "logging", 
    "server_settings", 
    "showIngameShop", 
    "switchHangarOverlaySoundFilter"
  ]
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings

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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "conditions", 
    "getBonusBattleType", 
    "getConditionsType", 
    "getTitle", 
    "setBonusBattleType", 
    "setTitle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crystals_promo/battle_type_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel.conditions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel"
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel.getBonusBattleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crystals_promo/battle_type_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel.getConditionsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crystals_promo/battle_type_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel.getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crystals_promo/battle_type_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel.setBonusBattleType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crystals_promo/battle_type_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel.setTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crystals_promo/battle_type_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypesEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "LEVELS", 
    "VEHICLES", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.CRYSTALS_INFO_SHOWN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getForDefeat", 
    "getForWin", 
    "getPosition", 
    "setForDefeat", 
    "setForWin", 
    "setPosition"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crystals_promo/condition_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel.getForDefeat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crystals_promo/condition_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel.getForWin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crystals_promo/condition_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel.getPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crystals_promo/condition_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel.setForDefeat

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crystals_promo/condition_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel.setForWin

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crystals_promo/condition_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel.setPosition

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crystals_promo/condition_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_CrystalsPromoView__appLoader", 
    "_CrystalsPromoView__createConditionModel", 
    "_CrystalsPromoView__fillBattleItemModel", 
    "_CrystalsPromoView__fillBattleTypesByVehicle", 
    "_CrystalsPromoView__goToShopHandler", 
    "_CrystalsPromoView__lobbyContext", 
    "_CrystalsPromoView__onServerSettingsChanged", 
    "_CrystalsPromoView__updateCondition", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView._CrystalsPromoView__createConditionModel

- Kind: method
- Signature: (position, win, defeat)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "position", 
      "win", 
      "defeat"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crystals_promo/crystals_promo_view.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView._CrystalsPromoView__fillBattleItemModel

- Kind: method
- Signature: (cls, model, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "model", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crystals_promo/crystals_promo_view.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView._CrystalsPromoView__fillBattleTypesByVehicle

- Kind: method
- Signature: (self, battleTypes, levelInfo, vehicleInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "battleTypes", 
      "levelInfo", 
      "vehicleInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crystals_promo/crystals_promo_view.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView._CrystalsPromoView__goToShopHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crystals_promo/crystals_promo_view.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView._CrystalsPromoView__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/helpers/server_settings.py", 
    "first_line": 3230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView._CrystalsPromoView__updateCondition

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crystals_promo/crystals_promo_view.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crystals_promo/crystals_promo_view.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crystals_promo/crystals_promo_view.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crystals_promo/crystals_promo_view.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView"
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "EQUIPMENT_TAB", 
    "INSTRUCTIONS_TAB", 
    "TANKS_TAB", 
    "_initialize", 
    "getBattleTypesByVehicle", 
    "getBattleTypesByVehicleType", 
    "getEquipmentPrice", 
    "getInstructionPrice", 
    "getIsChina", 
    "getSelectedTab", 
    "getSyncInitiator", 
    "getVehiclePrice", 
    "goToShop", 
    "setBattleTypesByVehicle", 
    "setEquipmentPrice", 
    "setInstructionPrice", 
    "setIsChina", 
    "setSelectedTab", 
    "setSyncInitiator", 
    "setVehiclePrice"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crystals_promo/crystals_promo_view_model.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.getBattleTypesByVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crystals_promo/crystals_promo_view_model.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.getBattleTypesByVehicleType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crystals_promo/crystals_promo_view_model.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.getEquipmentPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crystals_promo/crystals_promo_view_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.getInstructionPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crystals_promo/crystals_promo_view_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.getIsChina

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crystals_promo/crystals_promo_view_model.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.getSelectedTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crystals_promo/crystals_promo_view_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.getSyncInitiator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crystals_promo/crystals_promo_view_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.getVehiclePrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crystals_promo/crystals_promo_view_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.setBattleTypesByVehicle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crystals_promo/crystals_promo_view_model.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.setEquipmentPrice

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crystals_promo/crystals_promo_view_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.setInstructionPrice

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crystals_promo/crystals_promo_view_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.setIsChina

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crystals_promo/crystals_promo_view_model.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.setSelectedTab

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crystals_promo/crystals_promo_view_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.setSyncInitiator

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crystals_promo/crystals_promo_view_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.setVehiclePrice

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crystals_promo/crystals_promo_view_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "space"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaGuiType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appNS"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "appNS", 
      "isDown", 
      "key", 
      "mods"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "appNS", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/app_loader.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext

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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext"
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext"
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.IS_CHINA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.Origin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BATTLE_BOOSTERS", 
    "CONSUMABLES", 
    "HANGAR_BONS_SCREEN", 
    "HANGAR_TOP_MENU", 
    "HERO_TANK", 
    "STORAGE", 
    "WITHOUT_NAME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.ViewFlags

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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ViewFlags", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl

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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings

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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings", 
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

### gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings"
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings"
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings"
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings"
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings"
}

### gui.impl.lobby.crystals_promo.crystals_promo_view._DEFAULT_EQUIPMENT_PRICE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crystals_promo.crystals_promo_view._DEFAULT_INSTRUCTION_PRICE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crystals_promo.crystals_promo_view._DEFAULT_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crystals_promo.crystals_promo_view._DEFAULT_VEHICLE_DESCR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crystals_promo.crystals_promo_view._DEFAULT_VEHICLE_PRICE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crystals_promo.crystals_promo_view._logger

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

### gui.impl.lobby.crystals_promo.crystals_promo_view.findFirst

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

### gui.impl.lobby.crystals_promo.crystals_promo_view.getBonsDevicesUrl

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
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.getBonsInstructionsUrl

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
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.getBonsVehiclesUrl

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
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.getIntegralFormat

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/backport/backport_system_locale.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.showIngameShop

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "url", 
      "origin"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shop.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crystals_promo.crystals_promo_view.switchHangarOverlaySoundFilter

- Kind: function
- Signature: (on=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "on"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/sounds/filters.py", 
    "first_line": 54, 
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

- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel.getBonusBattleType (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel.getConditionsType (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel.getTitle (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel.setBonusBattleType (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel.setTitle (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel — DECLARES_PROPERTY → gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel.conditions (Runtime property descriptor)
- gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypeModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crystals_promo.crystals_promo_view.BattleTypesEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel.getForDefeat (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel.getForWin (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel.getPosition (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel.setForDefeat (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel.setForWin (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel.setPosition (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ConditionModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.getBattleTypesByVehicle (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.getBattleTypesByVehicleType (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.getEquipmentPrice (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.getInstructionPrice (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.getIsChina (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.getSelectedTab (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.getSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.getVehiclePrice (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.setBattleTypesByVehicle (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.setEquipmentPrice (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.setInstructionPrice (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.setIsChina (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.setSelectedTab (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.setSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel.setVehiclePrice (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView._CrystalsPromoView__createConditionModel (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView._CrystalsPromoView__fillBattleItemModel (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView._CrystalsPromoView__fillBattleTypesByVehicle (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView._CrystalsPromoView__goToShopHandler (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView._CrystalsPromoView__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView._CrystalsPromoView__updateCondition (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView._finalize (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView._initialize (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView — DECLARES_PROPERTY → gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crystals_promo.crystals_promo_view.CrystalsPromoView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.fini (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.init (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crystals_promo.crystals_promo_view.Origin — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewFlags — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.crystals_promo.crystals_promo_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crystals_promo.crystals_promo_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.crystals_promo.crystals_promo_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.crystals_promo.crystals_promo_view — IMPORTS → helpers.server_settings (Runtime module namespace reference)
- gui.impl.lobby.crystals_promo.crystals_promo_view — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:15Z | runtime_introspection | Read-only REPL inventory: 197 symbols and 186 relationships.
