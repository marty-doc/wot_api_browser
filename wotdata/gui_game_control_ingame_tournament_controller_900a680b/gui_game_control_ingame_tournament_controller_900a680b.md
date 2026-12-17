# gui.game_control.ingame_tournament_controller runtime API

- Module: gui.game_control.ingame_tournament_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:34Z
- Symbols: 263
- Resources: 0

## Runtime symbols

### gui.game_control.ingame_tournament_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
  "attribute_names": [
    "AccountSettings", 
    "CURRENT_REALM", 
    "CallbackDelayer", 
    "Configs", 
    "Event", 
    "EventManager", 
    "IEventsService", 
    "IGlobalListener", 
    "IIngameTournamentController", 
    "ILobbyContext", 
    "INGAME_TOURNAMENT_OLS_INTRO_SEEN", 
    "INGAME_TOURNAMENT_SECTION", 
    "INGAME_TOURNAMENT_WCI_INTRO_SEEN", 
    "IOffersDataProvider", 
    "IWebController", 
    "IngameTournamentBracketType", 
    "IngameTournamentController", 
    "IngameTournamentGetDataCtx", 
    "IngameTournamentLogoSize", 
    "IngameTournamentMatchState", 
    "IngameTournamentState", 
    "IngameTournamentType", 
    "IngameTournamentUrlType", 
    "URLMacros", 
    "_GroupData", 
    "_IngameTournamentData", 
    "_LeaderboardData", 
    "_MatchData", 
    "_PrizePoolData", 
    "_RewardData", 
    "_StageData", 
    "_TeamData", 
    "_logger", 
    "absolute_import", 
    "adisp_process", 
    "dependency", 
    "events", 
    "findFirst", 
    "first", 
    "g_eventBus", 
    "g_playerEvents", 
    "getServerUTCTime", 
    "getShopURL", 
    "iteritems", 
    "logging", 
    "showIngameShop", 
    "showOfferGiftsWindow", 
    "typing", 
    "viewvalues"
  ]
}

### gui.game_control.ingame_tournament_controller.AccountSettings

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

### gui.game_control.ingame_tournament_controller.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.AccountSettings", 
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

### gui.game_control.ingame_tournament_controller.CURRENT_REALM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.ingame_tournament_controller.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### gui.game_control.ingame_tournament_controller.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.ingame_tournament_controller.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.CallbackDelayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seconds", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.ingame_tournament_controller.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.Configs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
  "attribute_names": [
    "AB_FEATURE_TEST", 
    "ACHIEVEMENTS20_CONFIG", 
    "ADVANCED_ACHIEVEMENTS_CONFIG", 
    "ARENA_DYN_OBSTACLES_CONFIG", 
    "BATTLE_MATTERS_CONFIG", 
    "BATTLE_ROYALE_CONFIG", 
    "CHALLENGES_CONFIG", 
    "COLLECTIONS_CONFIG", 
    "COMMENDATIONS_CONFIG", 
    "CRYSTAL_REWARDS_CONFIG", 
    "CUSTOMIZATION_QUESTS", 
    "EASY_TANK_EQUIP_CONFIG", 
    "EPIC_CONFIG", 
    "FAIRPLAY_CONFIG", 
    "GAMEFACE_HUD_CONFIG", 
    "GIFTS_CONFIG", 
    "INGAME_TOURNAMENT_CONFIG", 
    "LIMITED_UI_CONFIG", 
    "LIVE_OPS_EVENTS_CONFIG", 
    "LOOTBOXES_TOOLTIP_CONFIG", 
    "MAPBOX_CONFIG", 
    "MAPS_IN_DEVELOPMENT_CONFIG", 
    "NOVICE_MATCHMAKING_SYSTEM", 
    "PERIPHERY_ROUTING_CONFIG", 
    "PERSONAL_RESERVES_CONFIG", 
    "PLAYER_SATISFACTION_CONFIG", 
    "PLAY_LIMITS_CONFIG", 
    "POSTMORTEM_SETTINGS_CONFIG", 
    "PRESTIGE_CONFIG", 
    "PRESTIGE_MILESTONES_CONFIG", 
    "PRE_BATTLE_HIGHLIGHTS_CONFIG", 
    "PRE_MODERATION_CONFIG", 
    "REFERRAL_PROGRAM_CONFIG", 
    "RENEWABLE_SUBSCRIPTION_CONFIG", 
    "SENIORITY_AWARDS_CONFIG", 
    "SPAM_PROTECTION_CONFIG", 
    "STEAM_SHADE_CONFIG", 
    "SYSTEM_CHANNELS", 
    "TRIGGER_SYSTEM_CONFIG", 
    "UI_LOGGING", 
    "UNIT_ASSEMBLER_CONFIG", 
    "VEH_PLAYLISTS_CONFIG", 
    "W2GT_CONFIG", 
    "WEEKLY_QUESTS_CONFIG", 
    "WEEKLY_QUESTS_CONFIGS", 
    "WINBACK_CONFIG", 
    "WTR_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.ingame_tournament_controller.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### gui.game_control.ingame_tournament_controller.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.EventManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.ingame_tournament_controller.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.EventManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ingame_tournament_controller.EventManager"
}

### gui.game_control.ingame_tournament_controller.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.EventManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IEventsService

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

### gui.game_control.ingame_tournament_controller.IEventsService.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IEventsService", 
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

### gui.game_control.ingame_tournament_controller.IEventsService.getEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IEventsService", 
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

### gui.game_control.ingame_tournament_controller.IEventsService.getEntryData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IEventsService", 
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

### gui.game_control.ingame_tournament_controller.IEventsService.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ingame_tournament_controller.IEventsService"
}

### gui.game_control.ingame_tournament_controller.IEventsService.startListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IEventsService", 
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

### gui.game_control.ingame_tournament_controller.IEventsService.stopListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IEventsService", 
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

### gui.game_control.ingame_tournament_controller.IEventsService.updateEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IEventsService", 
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

### gui.game_control.ingame_tournament_controller.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.game_control.ingame_tournament_controller.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IGlobalListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/listener.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IIngameTournamentController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "getCurrentShowmatch", 
    "getIsIntroSeen", 
    "getNextShowmatch", 
    "getOfferGiftsToken", 
    "getTokenStoreOpeningTime", 
    "getTournamentShowmatchPeriod", 
    "getTournamentState", 
    "isTournamentAvailable", 
    "onTournamentEntryPointUpdated", 
    "onTournamentWGCGDataUpdated", 
    "openOfferGifts", 
    "openShop", 
    "requestTournamentWGCGData", 
    "setIsIntroSeen"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.ingame_tournament_controller.IIngameTournamentController.getCurrentShowmatch

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IIngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5671, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IIngameTournamentController.getIsIntroSeen

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IIngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5683, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IIngameTournamentController.getNextShowmatch

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IIngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IIngameTournamentController.getOfferGiftsToken

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IIngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IIngameTournamentController.getTokenStoreOpeningTime

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IIngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5699, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IIngameTournamentController.getTournamentShowmatchPeriod

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IIngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5679, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IIngameTournamentController.getTournamentState

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IIngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5667, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IIngameTournamentController.isTournamentAvailable

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IIngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IIngameTournamentController.openOfferGifts

- Kind: method
- Signature: (self, tournamentType, overrideOnBackCallback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IIngameTournamentController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tournamentType", 
      "overrideOnBackCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5707, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IIngameTournamentController.openShop

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IIngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IIngameTournamentController.requestTournamentWGCGData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IIngameTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IIngameTournamentController.setIsIntroSeen

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IIngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.ILobbyContext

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

### gui.game_control.ingame_tournament_controller.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext", 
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

### gui.game_control.ingame_tournament_controller.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext", 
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

### gui.game_control.ingame_tournament_controller.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext", 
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

### gui.game_control.ingame_tournament_controller.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext", 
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

### gui.game_control.ingame_tournament_controller.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext"
}

### gui.game_control.ingame_tournament_controller.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext", 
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

### gui.game_control.ingame_tournament_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext", 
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

### gui.game_control.ingame_tournament_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext", 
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

### gui.game_control.ingame_tournament_controller.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext", 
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

### gui.game_control.ingame_tournament_controller.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext", 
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

### gui.game_control.ingame_tournament_controller.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext", 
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

### gui.game_control.ingame_tournament_controller.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext", 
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

### gui.game_control.ingame_tournament_controller.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext", 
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

### gui.game_control.ingame_tournament_controller.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext", 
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

### gui.game_control.ingame_tournament_controller.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext", 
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

### gui.game_control.ingame_tournament_controller.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext", 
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

### gui.game_control.ingame_tournament_controller.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext", 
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

### gui.game_control.ingame_tournament_controller.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext", 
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

### gui.game_control.ingame_tournament_controller.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext", 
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

### gui.game_control.ingame_tournament_controller.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext", 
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

### gui.game_control.ingame_tournament_controller.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext", 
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

### gui.game_control.ingame_tournament_controller.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext", 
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

### gui.game_control.ingame_tournament_controller.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext", 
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

### gui.game_control.ingame_tournament_controller.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext", 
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

### gui.game_control.ingame_tournament_controller.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext"
}

### gui.game_control.ingame_tournament_controller.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext", 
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

### gui.game_control.ingame_tournament_controller.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext", 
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

### gui.game_control.ingame_tournament_controller.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext", 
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

### gui.game_control.ingame_tournament_controller.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext", 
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

### gui.game_control.ingame_tournament_controller.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext", 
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

### gui.game_control.ingame_tournament_controller.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext", 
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

### gui.game_control.ingame_tournament_controller.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext", 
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

### gui.game_control.ingame_tournament_controller.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.ILobbyContext", 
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

### gui.game_control.ingame_tournament_controller.INGAME_TOURNAMENT_OLS_INTRO_SEEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.ingame_tournament_controller.INGAME_TOURNAMENT_SECTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.ingame_tournament_controller.INGAME_TOURNAMENT_WCI_INTRO_SEEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.ingame_tournament_controller.IOffersDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "fini", 
    "getAmountOfGiftsGenerated", 
    "getAvailableOffers", 
    "getAvailableOffersByToken", 
    "getCdnResourcePath", 
    "getOffer", 
    "getOfferByToken", 
    "getReceivedGifts", 
    "getUnlockedOffers", 
    "iAvailableOffers", 
    "iUnlockedOffers", 
    "init", 
    "isBannerSeen", 
    "isCdnResourcesReady", 
    "isOfferAvailable", 
    "isOfferUnlocked", 
    "isSynced", 
    "onOffersUpdated", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.ingame_tournament_controller.IOffersDataProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IOffersDataProvider.getAmountOfGiftsGenerated

- Kind: method
- Signature: (self, tokenID, mainTokenCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tokenID", 
      "mainTokenCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IOffersDataProvider.getAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onlyVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IOffersDataProvider.getAvailableOffersByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IOffersDataProvider.getCdnResourcePath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cdnRelativePath", 
      "relative"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IOffersDataProvider.getOffer

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IOffersDataProvider.getOfferByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IOffersDataProvider.getReceivedGifts

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IOffersDataProvider.getUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "onlyVisible", 
      "includeAllOffers"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IOffersDataProvider.iAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onlyVisible"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IOffersDataProvider.iUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "onlyVisible", 
      "includeAllOffers"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IOffersDataProvider.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IOffersDataProvider.isBannerSeen

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IOffersDataProvider.isCdnResourcesReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "timeout"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IOffersDataProvider.isOfferAvailable

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IOffersDataProvider.isOfferUnlocked

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IOffersDataProvider.isSynced

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ingame_tournament_controller.IOffersDataProvider"
}

### gui.game_control.ingame_tournament_controller.IOffersDataProvider.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IOffersDataProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IOffersDataProvider.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IOffersDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/offers.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IWebController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.ingame_tournament_controller.IWebController.addListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IWebController.changeState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IWebController.clearClanCommonDataCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IWebController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IWebController.getAccessTokenData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "force", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IWebController.getAccountProfile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IWebController.getClanCommonData

- Kind: method
- Signature: (self, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IWebController.getClanDbID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IWebController.getClanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanDbID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IWebController.getLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IWebController.getStateID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IWebController.getWebRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IWebController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IWebController.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IWebController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IWebController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IWebController.isLoggedOn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IWebController.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController"
}

### gui.game_control.ingame_tournament_controller.IWebController.login

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IWebController.onStateUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IWebController.removeListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IWebController.requestUsers

- Kind: method
- Signature: (self, dbIDs, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dbIDs", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IWebController.resyncLogin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceLogin"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IWebController.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController", 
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
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IWebController.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IWebController.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IWebController.updateClanCommonDataCache

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IWebController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cache"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/web.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IngameTournamentBracketType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DE", 
    "RR", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.ingame_tournament_controller.IngameTournamentController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_IngameTournamentController__eventsService", 
    "_IngameTournamentController__getConfig", 
    "_IngameTournamentController__getConfigByTournamentType", 
    "_IngameTournamentController__getNextUpdateTimestamp", 
    "_IngameTournamentController__lobbyContext", 
    "_IngameTournamentController__offersProvider", 
    "_IngameTournamentController__onConfigUpdated", 
    "_IngameTournamentController__onPrbDispatcherCreated", 
    "_IngameTournamentController__onServerSettingsChanged", 
    "_IngameTournamentController__updateTournamentEntryPoint", 
    "_IngameTournamentController__webCtrl", 
    "fini", 
    "getCurrentShowmatch", 
    "getIsIntroSeen", 
    "getNextShowmatch", 
    "getOfferGiftsToken", 
    "getTokenStoreOpeningTime", 
    "getTournamentShowmatchPeriod", 
    "getTournamentState", 
    "isTournamentAvailable", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "openOfferGifts", 
    "openShop", 
    "requestTournamentWGCGData", 
    "setIsIntroSeen"
  ], 
  "bases": [
    "skeletons.gui.game_control.IIngameTournamentController", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.game_control.ingame_tournament_controller.IngameTournamentController._IngameTournamentController__getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ingame_tournament_controller.py", 
    "first_line": 586, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IngameTournamentController._IngameTournamentController__getConfigByTournamentType

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ingame_tournament_controller.py", 
    "first_line": 589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IngameTournamentController._IngameTournamentController__getNextUpdateTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ingame_tournament_controller.py", 
    "first_line": 564, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IngameTournamentController._IngameTournamentController__onConfigUpdated

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ingame_tournament_controller.py", 
    "first_line": 543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IngameTournamentController._IngameTournamentController__onPrbDispatcherCreated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ingame_tournament_controller.py", 
    "first_line": 531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IngameTournamentController._IngameTournamentController__onServerSettingsChanged

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ingame_tournament_controller.py", 
    "first_line": 536, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IngameTournamentController._IngameTournamentController__updateTournamentEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ingame_tournament_controller.py", 
    "first_line": 547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IngameTournamentController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ingame_tournament_controller.py", 
    "first_line": 384, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IngameTournamentController.getCurrentShowmatch

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ingame_tournament_controller.py", 
    "first_line": 434, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IngameTournamentController.getIsIntroSeen

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ingame_tournament_controller.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IngameTournamentController.getNextShowmatch

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ingame_tournament_controller.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IngameTournamentController.getOfferGiftsToken

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ingame_tournament_controller.py", 
    "first_line": 493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IngameTournamentController.getTokenStoreOpeningTime

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ingame_tournament_controller.py", 
    "first_line": 489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IngameTournamentController.getTournamentShowmatchPeriod

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ingame_tournament_controller.py", 
    "first_line": 453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IngameTournamentController.getTournamentState

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ingame_tournament_controller.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IngameTournamentController.isTournamentAvailable

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ingame_tournament_controller.py", 
    "first_line": 410, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IngameTournamentController.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ingame_tournament_controller.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IngameTournamentController.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ingame_tournament_controller.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IngameTournamentController.openOfferGifts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tournamentType", 
      "overrideOnBackCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/game_control/ingame_tournament_controller.py", 
    "first_line": 497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IngameTournamentController.openShop

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentController", 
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

### gui.game_control.ingame_tournament_controller.IngameTournamentController.requestTournamentWGCGData

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentController", 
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

### gui.game_control.ingame_tournament_controller.IngameTournamentController.setIsIntroSeen

- Kind: method
- Signature: (self, tournamentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tournamentType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ingame_tournament_controller.py", 
    "first_line": 472, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IngameTournamentGetDataCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getRequestType", 
    "isAuthorizationRequired", 
    "isCaching", 
    "isClanSyncRequired"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.RequestCtx"
  ]
}

### gui.game_control.ingame_tournament_controller.IngameTournamentGetDataCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentGetDataCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/ingame_tournaments/context.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IngameTournamentGetDataCtx.isAuthorizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentGetDataCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/ingame_tournaments/context.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IngameTournamentGetDataCtx.isCaching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentGetDataCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/ingame_tournaments/context.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IngameTournamentGetDataCtx.isClanSyncRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.IngameTournamentGetDataCtx", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgcg/ingame_tournaments/context.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.IngameTournamentLogoSize

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "EXTRA_LARGE", 
    "LARGE", 
    "MEDIUM", 
    "SMALL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.ingame_tournament_controller.IngameTournamentMatchState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "COMPLETED", 
    "IN_LIVE", 
    "UPCOMING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.ingame_tournament_controller.IngameTournamentState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BETWEEN_SHOWMATCHES", 
    "FINISHED", 
    "INTRO", 
    "IN_PROGRESS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.ingame_tournament_controller.IngameTournamentType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "OLS", 
    "WCI", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.ingame_tournament_controller.IngameTournamentUrlType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DOUYIN", 
    "HUYA", 
    "TWITCH", 
    "YOUTUBE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.ingame_tournament_controller.URLMacros

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_URLMacros__MACROS_PREFIX", 
    "_getUserMacrosName", 
    "_replace", 
    "clear", 
    "hasMarcos", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.ingame_tournament_controller.URLMacros._getUserMacrosName

- Kind: method
- Signature: (self, macros)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.URLMacros", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "macros"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.URLMacros._replace

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.URLMacros", 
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

### gui.game_control.ingame_tournament_controller.URLMacros.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.URLMacros", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.URLMacros.hasMarcos

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.URLMacros", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/links.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.URLMacros.parse

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller.URLMacros", 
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

### gui.game_control.ingame_tournament_controller._GroupData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "fromParamsDict"
  ], 
  "bases": [
    "gui.game_control.ingame_tournament_controller._GroupData"
  ]
}

### gui.game_control.ingame_tournament_controller._GroupData.fromParamsDict

- Kind: method
- Signature: (cls, params, bracketType, stageIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller._GroupData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "params", 
      "bracketType", 
      "stageIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ingame_tournament_controller.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller._IngameTournamentData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_IngameTournamentData__getStreamUrlData", 
    "fromRequestResponse", 
    "getAllMatches", 
    "getLastPrizePoolUpdate", 
    "getLeaderboardDataByTeam", 
    "getLiveMatch", 
    "getRewardForPosition", 
    "getTotalRewardAmount", 
    "getUpcomingMatches", 
    "isDynamicPrizePool"
  ], 
  "bases": [
    "gui.game_control.ingame_tournament_controller._IngameTournamentData"
  ]
}

### gui.game_control.ingame_tournament_controller._IngameTournamentData._IngameTournamentData__getStreamUrlData

- Kind: method
- Signature: (cls, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller._IngameTournamentData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "params"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ingame_tournament_controller.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller._IngameTournamentData.fromRequestResponse

- Kind: method
- Signature: (cls, wgcgResponse)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller._IngameTournamentData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "wgcgResponse"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ingame_tournament_controller.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller._IngameTournamentData.getAllMatches

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller._IngameTournamentData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ingame_tournament_controller.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller._IngameTournamentData.getLastPrizePoolUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller._IngameTournamentData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ingame_tournament_controller.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller._IngameTournamentData.getLeaderboardDataByTeam

- Kind: method
- Signature: (self, teamID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller._IngameTournamentData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "teamID"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ingame_tournament_controller.py", 
    "first_line": 347, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller._IngameTournamentData.getLiveMatch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller._IngameTournamentData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ingame_tournament_controller.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller._IngameTournamentData.getRewardForPosition

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller._IngameTournamentData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "position"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ingame_tournament_controller.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller._IngameTournamentData.getTotalRewardAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller._IngameTournamentData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ingame_tournament_controller.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller._IngameTournamentData.getUpcomingMatches

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller._IngameTournamentData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ingame_tournament_controller.py", 
    "first_line": 319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller._IngameTournamentData.isDynamicPrizePool

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller._IngameTournamentData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ingame_tournament_controller.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller._LeaderboardData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "fromParamsData"
  ], 
  "bases": [
    "gui.game_control.ingame_tournament_controller._LeaderboardData"
  ]
}

### gui.game_control.ingame_tournament_controller._LeaderboardData.fromParamsData

- Kind: method
- Signature: (cls, paramsData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller._LeaderboardData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "paramsData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ingame_tournament_controller.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller._MatchData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "bestOf", 
    "fromParamsDict", 
    "state"
  ], 
  "bases": [
    "gui.game_control.ingame_tournament_controller._MatchData"
  ]
}

### gui.game_control.ingame_tournament_controller._MatchData.bestOf

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ingame_tournament_controller._MatchData"
}

### gui.game_control.ingame_tournament_controller._MatchData.fromParamsDict

- Kind: method
- Signature: (cls, params, bracketType, stageIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller._MatchData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "params", 
      "bracketType", 
      "stageIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ingame_tournament_controller.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller._MatchData.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ingame_tournament_controller._MatchData"
}

### gui.game_control.ingame_tournament_controller._PrizePoolData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "fromParamsData"
  ], 
  "bases": [
    "gui.game_control.ingame_tournament_controller._PrizePoolData"
  ]
}

### gui.game_control.ingame_tournament_controller._PrizePoolData.fromParamsData

- Kind: method
- Signature: (cls, paramsData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller._PrizePoolData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "paramsData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ingame_tournament_controller.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller._RewardData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "fromParamsDict"
  ], 
  "bases": [
    "gui.game_control.ingame_tournament_controller._RewardData"
  ]
}

### gui.game_control.ingame_tournament_controller._RewardData.fromParamsDict

- Kind: method
- Signature: (cls, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller._RewardData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ingame_tournament_controller.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller._StageData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "fromParamsDict"
  ], 
  "bases": [
    "gui.game_control.ingame_tournament_controller._StageData"
  ]
}

### gui.game_control.ingame_tournament_controller._StageData.fromParamsDict

- Kind: method
- Signature: (cls, params, stageIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller._StageData", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "params", 
      "stageIndex"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ingame_tournament_controller.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller._TeamData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_TeamData__getLogoSizeByStr", 
    "fromParamsDict"
  ], 
  "bases": [
    "gui.game_control.ingame_tournament_controller._TeamData"
  ]
}

### gui.game_control.ingame_tournament_controller._TeamData._TeamData__getLogoSizeByStr

- Kind: method
- Signature: (logoSizeStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller._TeamData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "logoSizeStr"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ingame_tournament_controller.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller._TeamData.fromParamsDict

- Kind: method
- Signature: (cls, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.ingame_tournament_controller._TeamData", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/ingame_tournament_controller.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller._logger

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

### gui.game_control.ingame_tournament_controller.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.findFirst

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

### gui.game_control.ingame_tournament_controller.first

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

### gui.game_control.ingame_tournament_controller.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### gui.game_control.ingame_tournament_controller.getServerUTCTime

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
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.getShopURL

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
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.game_control.ingame_tournament_controller.showIngameShop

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

### gui.game_control.ingame_tournament_controller.showOfferGiftsWindow

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "offerID", 
      "overrideSuccessCallback", 
      "overrideOnBackCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 1833, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.ingame_tournament_controller.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings._getValue (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings._readSection (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings._readUserSection (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings._setValue (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings.clearCache (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings.convert (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings.getCounters (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings.getFavorites (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings.getFilter (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings.getManualData (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings.getNotifications (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings.getSettings (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings.rebindKey (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings.setCounters (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings.setFavorites (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings.setFilter (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings.setManualData (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings.setNotifications (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings.setSettings (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller.CallbackDelayer — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.CallbackDelayer — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.CallbackDelayer — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.CallbackDelayer — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.CallbackDelayer.destroy (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.CallbackDelayer — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.CallbackDelayer — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller.Configs — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller.EventManager — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.EventManager.clear (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.EventManager — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.EventManager.register (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.EventManager — DECLARES_PROPERTY → gui.game_control.ingame_tournament_controller.EventManager.hasAnyListener (Runtime property descriptor)
- gui.game_control.ingame_tournament_controller.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller.Event — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.Event.clear (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller.IEventsService — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IEventsService.finalize (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IEventsService — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IEventsService.getEntries (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IEventsService — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IEventsService.getEntryData (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IEventsService — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IEventsService.startListening (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IEventsService — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IEventsService.stopListening (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IEventsService — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IEventsService.updateEntries (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IEventsService — DECLARES_PROPERTY → gui.game_control.ingame_tournament_controller.IEventsService.isAvailable (Runtime property descriptor)
- gui.game_control.ingame_tournament_controller.IEventsService — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller.IGlobalListener — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IGlobalListener — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IGlobalListener — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IGlobalListener — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller.IIngameTournamentController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IIngameTournamentController.getCurrentShowmatch (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IIngameTournamentController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IIngameTournamentController.getIsIntroSeen (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IIngameTournamentController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IIngameTournamentController.getNextShowmatch (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IIngameTournamentController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IIngameTournamentController.getOfferGiftsToken (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IIngameTournamentController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IIngameTournamentController.getTokenStoreOpeningTime (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IIngameTournamentController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IIngameTournamentController.getTournamentShowmatchPeriod (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IIngameTournamentController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IIngameTournamentController.getTournamentState (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IIngameTournamentController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IIngameTournamentController.isTournamentAvailable (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IIngameTournamentController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IIngameTournamentController.openOfferGifts (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IIngameTournamentController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IIngameTournamentController.openShop (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IIngameTournamentController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IIngameTournamentController.requestTournamentWGCGData (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IIngameTournamentController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IIngameTournamentController.setIsIntroSeen (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IIngameTournamentController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.ILobbyContext — DECLARES_PROPERTY → gui.game_control.ingame_tournament_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.ingame_tournament_controller.ILobbyContext — DECLARES_PROPERTY → gui.game_control.ingame_tournament_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.ingame_tournament_controller.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller.IOffersDataProvider — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IOffersDataProvider.fini (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IOffersDataProvider — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IOffersDataProvider — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IOffersDataProvider — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IOffersDataProvider — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IOffersDataProvider — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IOffersDataProvider.getOffer (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IOffersDataProvider — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IOffersDataProvider — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IOffersDataProvider — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IOffersDataProvider — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IOffersDataProvider — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IOffersDataProvider — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IOffersDataProvider.init (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IOffersDataProvider — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IOffersDataProvider — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IOffersDataProvider — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IOffersDataProvider — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IOffersDataProvider — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IOffersDataProvider.start (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IOffersDataProvider — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IOffersDataProvider.stop (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IOffersDataProvider — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IOffersDataProvider.update (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IOffersDataProvider — DECLARES_PROPERTY → gui.game_control.ingame_tournament_controller.IOffersDataProvider.isSynced (Runtime property descriptor)
- gui.game_control.ingame_tournament_controller.IOffersDataProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller.IWebController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IWebController.addListener (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IWebController.changeState (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IWebController.fini (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IWebController.getAccountProfile (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IWebController.getClanCommonData (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IWebController.getClanDbID (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IWebController.getClanDossier (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IWebController.getLimits (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IWebController.getStateID (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IWebController.getWebRequester (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IWebController.init (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IWebController.invalidate (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IWebController.isAvailable (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IWebController.isEnabled (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IWebController.isLoggedOn (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IWebController.login (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IWebController.onStateUpdated (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IWebController.removeListener (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IWebController.requestUsers (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IWebController.resyncLogin (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IWebController.sendRequest (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IWebController.start (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IWebController.stop (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IWebController — DECLARES_PROPERTY → gui.game_control.ingame_tournament_controller.IWebController.isStarted (Runtime property descriptor)
- gui.game_control.ingame_tournament_controller.IWebController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller.IngameTournamentBracketType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller.IngameTournamentController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IngameTournamentController._IngameTournamentController__getConfig (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IngameTournamentController._IngameTournamentController__getConfigByTournamentType (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IngameTournamentController._IngameTournamentController__getNextUpdateTimestamp (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IngameTournamentController._IngameTournamentController__onConfigUpdated (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IngameTournamentController._IngameTournamentController__onPrbDispatcherCreated (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IngameTournamentController._IngameTournamentController__onServerSettingsChanged (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IngameTournamentController._IngameTournamentController__updateTournamentEntryPoint (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IngameTournamentController.fini (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IngameTournamentController.getCurrentShowmatch (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IngameTournamentController.getIsIntroSeen (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IngameTournamentController.getNextShowmatch (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IngameTournamentController.getOfferGiftsToken (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IngameTournamentController.getTokenStoreOpeningTime (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IngameTournamentController.getTournamentShowmatchPeriod (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IngameTournamentController.getTournamentState (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IngameTournamentController.isTournamentAvailable (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IngameTournamentController.onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IngameTournamentController.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IngameTournamentController.openOfferGifts (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IngameTournamentController.openShop (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IngameTournamentController.requestTournamentWGCGData (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentController — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IngameTournamentController.setIsIntroSeen (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentController — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller.IngameTournamentController — INHERITS → skeletons.gui.game_control.IIngameTournamentController (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller.IngameTournamentGetDataCtx — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IngameTournamentGetDataCtx.getRequestType (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentGetDataCtx — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IngameTournamentGetDataCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentGetDataCtx — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IngameTournamentGetDataCtx.isCaching (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentGetDataCtx — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.IngameTournamentGetDataCtx.isClanSyncRequired (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.IngameTournamentGetDataCtx — INHERITS → gui.shared.utils.requesters.abstract.RequestCtx (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller.IngameTournamentLogoSize — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller.IngameTournamentMatchState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller.IngameTournamentState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller.IngameTournamentType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller.IngameTournamentUrlType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller.URLMacros — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.URLMacros._getUserMacrosName (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.URLMacros — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.URLMacros._replace (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.URLMacros — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.URLMacros.clear (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.URLMacros — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.URLMacros.hasMarcos (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.URLMacros — DECLARES_METHOD → gui.game_control.ingame_tournament_controller.URLMacros.parse (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller.URLMacros — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller._GroupData — DECLARES_METHOD → gui.game_control.ingame_tournament_controller._GroupData.fromParamsDict (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller._GroupData — INHERITS → gui.game_control.ingame_tournament_controller._GroupData (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller._IngameTournamentData — DECLARES_METHOD → gui.game_control.ingame_tournament_controller._IngameTournamentData._IngameTournamentData__getStreamUrlData (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller._IngameTournamentData — DECLARES_METHOD → gui.game_control.ingame_tournament_controller._IngameTournamentData.fromRequestResponse (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller._IngameTournamentData — DECLARES_METHOD → gui.game_control.ingame_tournament_controller._IngameTournamentData.getAllMatches (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller._IngameTournamentData — DECLARES_METHOD → gui.game_control.ingame_tournament_controller._IngameTournamentData.getLastPrizePoolUpdate (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller._IngameTournamentData — DECLARES_METHOD → gui.game_control.ingame_tournament_controller._IngameTournamentData.getLeaderboardDataByTeam (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller._IngameTournamentData — DECLARES_METHOD → gui.game_control.ingame_tournament_controller._IngameTournamentData.getLiveMatch (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller._IngameTournamentData — DECLARES_METHOD → gui.game_control.ingame_tournament_controller._IngameTournamentData.getRewardForPosition (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller._IngameTournamentData — DECLARES_METHOD → gui.game_control.ingame_tournament_controller._IngameTournamentData.getTotalRewardAmount (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller._IngameTournamentData — DECLARES_METHOD → gui.game_control.ingame_tournament_controller._IngameTournamentData.getUpcomingMatches (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller._IngameTournamentData — DECLARES_METHOD → gui.game_control.ingame_tournament_controller._IngameTournamentData.isDynamicPrizePool (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller._IngameTournamentData — INHERITS → gui.game_control.ingame_tournament_controller._IngameTournamentData (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller._LeaderboardData — DECLARES_METHOD → gui.game_control.ingame_tournament_controller._LeaderboardData.fromParamsData (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller._LeaderboardData — INHERITS → gui.game_control.ingame_tournament_controller._LeaderboardData (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller._MatchData — DECLARES_METHOD → gui.game_control.ingame_tournament_controller._MatchData.fromParamsDict (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller._MatchData — DECLARES_PROPERTY → gui.game_control.ingame_tournament_controller._MatchData.bestOf (Runtime property descriptor)
- gui.game_control.ingame_tournament_controller._MatchData — DECLARES_PROPERTY → gui.game_control.ingame_tournament_controller._MatchData.state (Runtime property descriptor)
- gui.game_control.ingame_tournament_controller._MatchData — INHERITS → gui.game_control.ingame_tournament_controller._MatchData (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller._PrizePoolData — DECLARES_METHOD → gui.game_control.ingame_tournament_controller._PrizePoolData.fromParamsData (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller._PrizePoolData — INHERITS → gui.game_control.ingame_tournament_controller._PrizePoolData (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller._RewardData — DECLARES_METHOD → gui.game_control.ingame_tournament_controller._RewardData.fromParamsDict (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller._RewardData — INHERITS → gui.game_control.ingame_tournament_controller._RewardData (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller._StageData — DECLARES_METHOD → gui.game_control.ingame_tournament_controller._StageData.fromParamsDict (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller._StageData — INHERITS → gui.game_control.ingame_tournament_controller._StageData (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller._TeamData — DECLARES_METHOD → gui.game_control.ingame_tournament_controller._TeamData._TeamData__getLogoSizeByStr (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller._TeamData — DECLARES_METHOD → gui.game_control.ingame_tournament_controller._TeamData.fromParamsDict (Runtime class dictionary)
- gui.game_control.ingame_tournament_controller._TeamData — INHERITS → gui.game_control.ingame_tournament_controller._TeamData (Runtime class __bases__)
- gui.game_control.ingame_tournament_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.ingame_tournament_controller — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.game_control.ingame_tournament_controller — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.game_control.ingame_tournament_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.game_control.ingame_tournament_controller — IMPORTS → logging (Runtime module namespace reference)
- gui.game_control.ingame_tournament_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:34Z | runtime_introspection | Read-only REPL inventory: 263 symbols and 258 relationships.
