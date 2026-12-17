# comp7_core.gui.battle_control.controllers.comp7_voip_ctrl runtime API

- Module: comp7_core.gui.battle_control.controllers.comp7_voip_ctrl
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:58:26Z
- Symbols: 138
- Resources: 0

## Runtime symbols

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "ARENA_PERIOD", 
    "AccountSettings", 
    "BATTLE_CTRL_ID", 
    "BigWorld", 
    "COMP7_IS_VOIP_IN_BATTLE_ACTIVATED", 
    "ClientActionMessage", 
    "CommandMapping", 
    "Comp7VOIPController", 
    "IBattleSessionProvider", 
    "IComp7VOIPController", 
    "IS_CHINA", 
    "Keys", 
    "R", 
    "REQUEST_COOLDOWN", 
    "SoundGroups", 
    "VOIP", 
    "_VOICE_CHAT_ENTER_SOUND_EVENT", 
    "_VOICE_CHAT_EXIT_SOUND_EVENT", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "event_dispatcher", 
    "g_keyEventHandlers", 
    "g_messengerEvents", 
    "getKey", 
    "getReadableKey", 
    "logging", 
    "typing"
  ]
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.ARENA_BONUS_TYPE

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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.ARENA_PERIOD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings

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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings", 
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

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.BATTLE_CTRL_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "COMP7_VEHICLE_BAN_CTRL", 
    "COMP7_VOIP_CTRL", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.BATTLE_CTRL_ID", 
    "constants_utils.ConstInjector"
  ]
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.COMP7_IS_VOIP_IN_BATTLE_ACTIVATED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.ClientActionMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getMessage", 
    "getType", 
    "setMessage"
  ], 
  "bases": [
    "messenger.proto.interfaces.IChatMessage"
  ]
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.ClientActionMessage.getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.ClientActionMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_messages.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.ClientActionMessage.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.ClientActionMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_messages.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.ClientActionMessage.setMessage

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.ClientActionMessage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_messages.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_Comp7VOIPController__VOIPManager", 
    "_Comp7VOIPController__arenaBonusType", 
    "_Comp7VOIPController__clearCooldown", 
    "_Comp7VOIPController__cooldownCallback", 
    "_Comp7VOIPController__getMessage", 
    "_Comp7VOIPController__handleKeyEvent", 
    "_Comp7VOIPController__isSoloPlayer", 
    "_Comp7VOIPController__isTeamChannelAvailable", 
    "_Comp7VOIPController__messageShown", 
    "_Comp7VOIPController__onChannelAvailable", 
    "_Comp7VOIPController__restoreChannelState", 
    "_Comp7VOIPController__sessionProvider", 
    "_Comp7VOIPController__subscribe", 
    "_Comp7VOIPController__tryActivateVOIP", 
    "_Comp7VOIPController__tryShowInfoMessage", 
    "_Comp7VOIPController__unsubscribe", 
    "arenaLoadCompleted", 
    "getControllerID", 
    "isJoined", 
    "isTeamChannelAvailable", 
    "isTeamVoipEnabled", 
    "isVoipEnabled", 
    "isVoipSupported", 
    "startControl", 
    "stopControl", 
    "toggleChannelConnection"
  ], 
  "bases": [
    "comp7_core.gui.battle_control.interfaces.IComp7VOIPController"
  ]
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController._Comp7VOIPController__VOIPManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController"
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController._Comp7VOIPController__arenaBonusType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController"
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController._Comp7VOIPController__clearCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_voip_ctrl.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController._Comp7VOIPController__getMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_voip_ctrl.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController._Comp7VOIPController__handleKeyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_voip_ctrl.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController._Comp7VOIPController__isSoloPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_voip_ctrl.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController._Comp7VOIPController__onChannelAvailable

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_voip_ctrl.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController._Comp7VOIPController__restoreChannelState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_voip_ctrl.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController._Comp7VOIPController__subscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_voip_ctrl.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController._Comp7VOIPController__tryActivateVOIP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_voip_ctrl.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController._Comp7VOIPController__tryShowInfoMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_voip_ctrl.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController._Comp7VOIPController__unsubscribe

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_voip_ctrl.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController.arenaLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_voip_ctrl.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_voip_ctrl.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController.isJoined

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController"
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController.isTeamChannelAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController"
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController.isTeamVoipEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController"
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController.isVoipEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController"
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController.isVoipSupported

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController"
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController.startControl

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_voip_ctrl.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_voip_ctrl.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController.toggleChannelConnection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "automatic"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/controllers/comp7_voip_ctrl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "hitDirYaw", 
      "attackerID", 
      "damage", 
      "isBlocked", 
      "critFlags", 
      "isHighExplosive", 
      "damagedID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "component"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1034, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider"
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider"
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider"
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1046, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "value", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider"
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider"
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1067, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1030, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1022, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "repairPointIndex", 
      "action", 
      "nextActionTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "allowDelay"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1002, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "isPlayerVehicle", 
      "vehicleID", 
      "newHealth", 
      "attackerID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider"
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vProxy", 
      "isImmediate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isPlayerVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1010, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "extraData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "isJoined", 
    "isTeamChannelAvailable", 
    "isTeamVoipEnabled", 
    "isVoipEnabled", 
    "isVoipSupported", 
    "toggleChannelConnection"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaLoadController"
  ]
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController.isJoined

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController"
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController.isTeamChannelAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController"
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController.isTeamVoipEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController"
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController.isVoipEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController"
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController.isVoipSupported

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController"
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController.toggleChannelConnection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/gui/battle_control/interfaces.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IS_CHINA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.REQUEST_COOLDOWN

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 84, 
  "attribute_names": [
    "ABILITIES", 
    "ANONYMIZER", 
    "APPLY_ADDITIONAL_XP", 
    "BADGES", 
    "BLUEPRINTS_CONVERT_SALE", 
    "BPF_COMMAND", 
    "BPF_SEEN", 
    "BUY_BATTLE_PASS", 
    "BUY_BATTLE_PASS_LEVELS", 
    "CALL_GM_METHOD", 
    "CHANGE_EVENT_ENQUEUE_DATA", 
    "CLIENT_LOG_UX_DATA_COOLDOWN", 
    "CLIENT_LOG_XMPP_DATA_COOLDOWN", 
    "CMD_BUY_VEHICLE", 
    "CMD_CHALLENGES_CHEAT", 
    "CMD_CHALLENGE_ACTIVATE", 
    "CMD_CHALLENGE_RESTART", 
    "CMD_CHALLENGE_SURRENDER", 
    "CMD_EASY_TANK_EQUIP_APPLY", 
    "CMD_EQUIP_OPT_DEVS_SEQUENCE", 
    "CMD_EQUIP_TMAN", 
    "CMD_EXCHANGE", 
    "CMD_FREE_XP_CONV", 
    "CMD_PET_SYSTEM_ADD_SYNERGY", 
    "CMD_PET_SYSTEM_BUY_PET", 
    "CMD_PET_SYSTEM_INTERACT_WITH_EVENT", 
    "CMD_PET_SYSTEM_SELECT_ACTIVE_PET", 
    "CMD_PET_SYSTEM_SELECT_ACTIVE_PET_BONUS", 
    "CMD_PET_SYSTEM_SELECT_PET_NAME", 
    "CMD_PET_SYSTEM_SELECT_PET_STATE_BEHAVIOR", 
    "CMD_REMOVE_ONBOARDING", 
    "CMD_SELLING", 
    "CMD_TMAN_RESTORE", 
    "COMPLEX_OPERATION", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "DISMOUNT_ENHANCEMENT", 
    "EQUIP_ENHANCEMENT", 
    "EQUIP_OPTDEV", 
    "FILL_ALL_TANKMEN_SKILLS", 
    "FLUSH_RELATIONS", 
    "FL_REWARD", 
    "GM_KEEP_ALIVE", 
    "LOOTBOX", 
    "LOOTBOX_REROLL", 
    "MAKE_DENUNCIATION", 
    "MAPS_TRAINING_INITIAL_CONFIGURATION", 
    "NATION_CHANGE", 
    "PAWN_FREE_AWARD_LIST", 
    "PLAYERS_GLOBAL_RATING", 
    "PLAYER_CLAN_INFO", 
    "PLAYER_DOSSIER", 
    "PLAYER_GLOBAL_RATING", 
    "POST_PROGRESSION_BASE", 
    "POST_PROGRESSION_CELL", 
    "PREBATTLE_CREATION", 
    "PREBATTLE_INVITES", 
    "PREBATTLE_JOIN", 
    "PREBATTLE_NOT_READY", 
    "PREBATTLE_TEAM_NOT_READY", 
    "PREFERRED_MAPS", 
    "RECEIVE_OFFER_GIFT", 
    "RECEIVE_OFFER_GIFT_MULTIPLE", 
    "REPAIR_VEHICLE", 
    "REQUEST_CHAT_TOKEN", 
    "REQUEST_TOKEN", 
    "REQUEST_WEB_TOKEN", 
    "RESET_ALL_TANKMEN_SKILLS", 
    "RUN_QUEST", 
    "SEND_INVITATION_COOLDOWN", 
    "SET_ACHIEVEMENTS20_LAYOUT", 
    "SET_OFFER_BANNER_SEEN", 
    "SET_VIVOX_PRESENCE", 
    "SINGLE_TOKEN", 
    "SYNC_GIFTS", 
    "TANKMAN_RESPECIALIZE", 
    "UNIT_BROWSER_REFRESH", 
    "UNIT_CHANGE_FLAGS", 
    "UNIT_SET_READY", 
    "UNIT_UPDATE_EXTRAS", 
    "UPDATE_IN_BATTLE_PLAYER_RELATIONS", 
    "VEHICLE_BAN_SELECTION", 
    "VEHICLE_IN_BATTLE_SWITCH", 
    "WATCH_REPLAY"
  ], 
  "bases": []
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl._VOICE_CHAT_ENTER_SOUND_EVENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl._VOICE_CHAT_EXIT_SOUND_EVENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.getKey

- Kind: function
- Signature: (command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/key_mapping.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.getReadableKey

- Kind: function
- Signature: (command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/key_mapping.py", 
    "first_line": 217, 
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

- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings._getValue (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings._readSection (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings._readUserSection (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings._setValue (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.clearCache (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.clearVersionedRules (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.completeVersionedRules (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.convert (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getBattleHints (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getCounters (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getFavorites (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getFilter (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getFilterDefault (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getFilterDefaults (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getManualData (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getNewbieHints (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getNotificationDefault (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getNotifications (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getSessionSettings (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getSettings (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getSettingsDefault (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getUIFlag (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.isCleanPC (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.rebindKey (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setBattleHints (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setCounters (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setFavorites (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setFilter (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setManualData (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setNewbieHints (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setNotifications (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setSessionSettings (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setSettings (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setUIFlag (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.BATTLE_CTRL_ID — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.BATTLE_CTRL_ID — INHERITS → gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.ClientActionMessage — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.ClientActionMessage.getMessage (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.ClientActionMessage — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.ClientActionMessage.getType (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.ClientActionMessage — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.ClientActionMessage.setMessage (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.ClientActionMessage — INHERITS → messenger.proto.interfaces.IChatMessage (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController._Comp7VOIPController__clearCooldown (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController._Comp7VOIPController__getMessage (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController._Comp7VOIPController__handleKeyEvent (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController._Comp7VOIPController__isSoloPlayer (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController._Comp7VOIPController__onChannelAvailable (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController._Comp7VOIPController__restoreChannelState (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController._Comp7VOIPController__subscribe (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController._Comp7VOIPController__tryActivateVOIP (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController._Comp7VOIPController__tryShowInfoMessage (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController._Comp7VOIPController__unsubscribe (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController.arenaLoadCompleted (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController.getControllerID (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController.startControl (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController.stopControl (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController.toggleChannelConnection (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController — DECLARES_PROPERTY → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController._Comp7VOIPController__VOIPManager (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController — DECLARES_PROPERTY → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController._Comp7VOIPController__arenaBonusType (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController — DECLARES_PROPERTY → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController.isJoined (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController — DECLARES_PROPERTY → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController.isTeamChannelAvailable (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController — DECLARES_PROPERTY → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController.isTeamVoipEnabled (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController — DECLARES_PROPERTY → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController.isVoipEnabled (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController — DECLARES_PROPERTY → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController.isVoipSupported (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.Comp7VOIPController — INHERITS → comp7_core.gui.battle_control.interfaces.IComp7VOIPController (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider — DECLARES_PROPERTY → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController — DECLARES_METHOD → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController.toggleChannelConnection (Runtime class dictionary)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController — DECLARES_PROPERTY → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController.isJoined (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController — DECLARES_PROPERTY → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController.isTeamChannelAvailable (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController — DECLARES_PROPERTY → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController.isTeamVoipEnabled (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController — DECLARES_PROPERTY → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController.isVoipEnabled (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController — DECLARES_PROPERTY → comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController.isVoipSupported (Runtime property descriptor)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl.IComp7VOIPController — INHERITS → gui.battle_control.arena_info.interfaces.IArenaLoadController (Runtime class __bases__)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl — IMPORTS → BigWorld (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl — IMPORTS → CommandMapping (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl — IMPORTS → Keys (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl — IMPORTS → SoundGroups (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl — IMPORTS → VOIP (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl — IMPORTS → gui.battle_control.event_dispatcher (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl — IMPORTS → logging (Runtime module namespace reference)
- comp7_core.gui.battle_control.controllers.comp7_voip_ctrl — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:58:26Z | runtime_introspection | Read-only REPL inventory: 138 symbols and 139 relationships.
