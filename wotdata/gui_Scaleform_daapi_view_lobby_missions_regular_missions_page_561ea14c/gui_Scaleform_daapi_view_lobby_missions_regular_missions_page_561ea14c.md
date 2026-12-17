# gui.Scaleform.daapi.view.lobby.missions.regular.missions_page runtime API

- Module: gui.Scaleform.daapi.view.lobby.missions.regular.missions_page
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:32:35Z
- Symbols: 669
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    "AccountSettings", 
    "BUTTON_LINKAGES", 
    "BattleMattersSoundEnv", 
    "BigWorld", 
    "EVENT_BUS_SCOPE", 
    "ElenMissionView", 
    "GUI_ITEM_TYPE", 
    "GuiGlobalSpaceID", 
    "HIDE_DONE", 
    "HIDE_UNAVAILABLE", 
    "IAppLoader", 
    "IBattleMattersController", 
    "IEventBoardController", 
    "IEventsCache", 
    "IGameSessionController", 
    "IHangarSpaceSwitchController", 
    "ILimitedUIController", 
    "ILiveOpsWebEventsController", 
    "ILobbyContext", 
    "IMapboxController", 
    "IMarathonEventsController", 
    "IRankedBattlesController", 
    "IWinbackController", 
    "LUI_RULES", 
    "ListDAAPIDataProvider", 
    "LobbySubView", 
    "LobbySubViewEnv", 
    "MARATHONS_START_TAB_INDEX", 
    "MISSIONS_PAGE", 
    "MarathonPageSoundEnv", 
    "MissionView", 
    "MissionViewBase", 
    "MissionsCategoriesSoundEnv", 
    "MissionsEvent", 
    "MissionsEventsSoundEnv", 
    "MissionsListViewBaseMeta", 
    "MissionsPage", 
    "MissionsPageMeta", 
    "MissionsPremiumSoundEnv", 
    "NON_FLASH_TABS", 
    "QUESTS", 
    "QUESTS_ALIASES", 
    "R", 
    "RES_ICONS", 
    "SFViewLoadParams", 
    "TABS_DATA_ORDERED", 
    "TABS_WITHOUT_COMMON_MUSIC", 
    "TASKS_SOUND_SPACE", 
    "TabData", 
    "VIEW_ALIAS", 
    "Windowing", 
    "_GroupedQuestsProvider", 
    "_ms", 
    "absolute_import", 
    "adisp_process", 
    "adispasync", 
    "backport", 
    "caches", 
    "checkEventExist", 
    "dependency", 
    "events", 
    "g_clientUpdateManager", 
    "g_currentVehicle", 
    "g_eventBus", 
    "getMarathons", 
    "getTypeOfCompactDescr", 
    "hideMissionDetails", 
    "isBattleMattersQuestID", 
    "marathon", 
    "marathonIndex", 
    "missions_group_packers", 
    "namedtuple", 
    "setHideDoneFilter", 
    "settings", 
    "showHangar", 
    "showMissionDetails", 
    "text_styles", 
    "typing", 
    "viewitems", 
    "viewvalues", 
    "weakref", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings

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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.BUTTON_LINKAGES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BUTTON_BLACK", 
    "BUTTON_LINK", 
    "BUTTON_NORMAL", 
    "BUTTON_RED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.BattleMattersSoundEnv

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ElenMissionView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_ElenMissionView__updateEvents", 
    "_dispose", 
    "_onEventsUpdate", 
    "_onEventsUpdateAsync", 
    "_populate", 
    "_setMaintenance", 
    "eventsController", 
    "onInventoryUpdate", 
    "openMissionDetailsView"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ElenMissionView._ElenMissionView__updateEvents

- Kind: method
- Signature: (self, eventsData, playerData, myEventsTop)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ElenMissionView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventsData", 
      "playerData", 
      "myEventsTop"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 971, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ElenMissionView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ElenMissionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ElenMissionView._onEventsUpdate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ElenMissionView", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ElenMissionView._onEventsUpdateAsync

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ElenMissionView", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ElenMissionView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ElenMissionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 919, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ElenMissionView._setMaintenance

- Kind: method
- Signature: (self, visible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ElenMissionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "visible"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 968, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ElenMissionView.onInventoryUpdate

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ElenMissionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ElenMissionView.openMissionDetailsView

- Kind: method
- Signature: (self, eventID, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ElenMissionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_helpers.py", 
    "first_line": 968, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.GuiGlobalSpaceID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BATTLE", 
    "BATTLE_LOADING", 
    "LOBBY", 
    "LOGIN", 
    "UNDEFINED", 
    "WAITING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.HIDE_DONE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.HIDE_UNAVAILABLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader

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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "fini", 
    "getBattleMattersQuests", 
    "getCompensationBattleMattersQuests", 
    "getCompletedBattleMattersQuests", 
    "getCompletedBattleMattersQuestsCount", 
    "getCountBattleMattersQuests", 
    "getCurrentQuest", 
    "getDelayedRewardCurrencyToken", 
    "getDelayedRewardToken", 
    "getFinalQuest", 
    "getIntermediateQuests", 
    "getNotCompletedBattleMattersQuests", 
    "getQuestByIdx", 
    "getQuestProgress", 
    "getQuestsWithDelayedReward", 
    "getRegularBattleMattersQuests", 
    "getSelectedVehicle", 
    "hasAccessToken", 
    "hasDelayedRewards", 
    "hasDelayedRewardsInQuest", 
    "hasLinkedIntermediateQuest", 
    "init", 
    "isActive", 
    "isBattleMattersQuest", 
    "isBattleMattersQuestID", 
    "isCompensationBattleMattersQuest", 
    "isCompensationBattleMattersQuestID", 
    "isEnabled", 
    "isFinalQuest", 
    "isFinished", 
    "isIntermediateBattleMattersQuest", 
    "isIntermediateBattleMattersQuestID", 
    "isPaused", 
    "isRegularBattleMattersQuest", 
    "isRegularBattleMattersQuestID", 
    "onFinish", 
    "onStateChanged", 
    "progressWatcher", 
    "showAwardView"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.getBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.getCompensationBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.getCompletedBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.getCompletedBattleMattersQuestsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.getCountBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.getCurrentQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.getDelayedRewardCurrencyToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.getDelayedRewardToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.getFinalQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.getIntermediateQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.getNotCompletedBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.getQuestByIdx

- Kind: method
- Signature: (self, questIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.getQuestProgress

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.getQuestsWithDelayedReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.getRegularBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.getSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.hasAccessToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.hasDelayedRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.hasDelayedRewardsInQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.hasLinkedIntermediateQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.isBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.isBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.isCompensationBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.isCompensationBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.isFinalQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.isIntermediateBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.isIntermediateBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.isRegularBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.isRegularBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.progressWatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.showAwardView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "questsData", 
      "clientCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_matters.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "cleanEventsData", 
    "getEvents", 
    "getEventsSettingsData", 
    "getHangarFlag", 
    "getHangarFlagData", 
    "getLeaderboard", 
    "getMyEventsTopData", 
    "getMyLeaderboardInfo", 
    "getPlayerEventsData", 
    "getPlayerProgression", 
    "hasEvents", 
    "isElenQuestsStatusWrong", 
    "joinEvent", 
    "leaveEvent", 
    "updateHangarFlag"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController.cleanEventsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/event_boards_controllers.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController.getEvents

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController.getEventsSettingsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/event_boards_controllers.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController.getHangarFlag

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController.getHangarFlagData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/event_boards_controllers.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController.getLeaderboard

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController.getMyEventsTopData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/event_boards_controllers.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController.getMyLeaderboardInfo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController.getPlayerEventsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/event_boards_controllers.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController.getPlayerProgression

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController.hasEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/event_boards_controllers.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController.isElenQuestsStatusWrong

- Kind: method
- Signature: (self, currentEvent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currentEvent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/event_boards_controllers.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController.joinEvent

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController.leaveEvent

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController.updateHangarFlag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/event_boards_controllers.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includePersonalMissions", 
      "specialQuestsGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "default"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "booster", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tokenID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "includeEpic"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "filterFunc", 
      "makeRelations"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "item", 
      "isBuying", 
      "forCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "branch"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "item", 
      "rentPackage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "qID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDisconnected"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/server_events.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController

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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController.battlesCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController.getCurfewBlockTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController.getDailyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController.getKickAtTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController.getParentControlNotificationMeta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController.getWeeklyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController.incBattlesCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController.isAdult

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController.isNonFriendPrivateMessagesForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController.isParentControlActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController.isParentControlEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController.isPlayTimeBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController.isPrivateMessagesForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController.isSessionStartedThisDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController.lastBanMsg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController.privateMessagesRestrictionReason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController.sessionDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController.sessionStartedAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IHangarSpaceSwitchController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "hangarSpaceUpdate", 
    "lockHangarOverride", 
    "onCheckSceneChange", 
    "onSpaceUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IHangarSpaceSwitchController.hangarSpaceUpdate

- Kind: method
- Signature: (self, sceneName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IHangarSpaceSwitchController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sceneName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IHangarSpaceSwitchController.lockHangarOverride

- Kind: method
- Signature: (self, sceneName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IHangarSpaceSwitchController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sceneName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController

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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController.completeAllRules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController.completeAllRulesByTypes

- Kind: method
- Signature: (self, ruleTypes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController.completeRule

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController.configVersion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController.isInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController.isRuleCompleted

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController.isUserSettingsMayShow

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController.startObserve

- Kind: method
- Signature: (self, ruleID, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController.startObserves

- Kind: method
- Signature: (self, ruleIDs, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController.stopObserve

- Kind: method
- Signature: (self, ruleID, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController.stopObserves

- Kind: method
- Signature: (self, ruleIDs, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController.version

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "canShowEventsTab", 
    "canShowHangarEntryPoint", 
    "eventConfig", 
    "eventEnd", 
    "eventStart", 
    "eventState", 
    "eventUniqueName", 
    "eventUrl", 
    "getEventTabVisited", 
    "getIsFirstEventEntry", 
    "isEnabled", 
    "isEntryPointSmall", 
    "isHighQualityPreset", 
    "markEventEntered", 
    "markEventTabVisited", 
    "onEventStateChanged", 
    "onSettingsChanged", 
    "postEventEnd", 
    "preEventStart", 
    "previousEventState"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController.canShowEventsTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController.canShowHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController.eventConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController.eventEnd

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController.eventStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController.eventState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController.eventUniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController.eventUrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController.getEventTabVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController.getIsFirstEventEntry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5090, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController.isEntryPointSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController.isHighQualityPreset

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController.markEventEntered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController.markEventTabVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 5190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController.postEventEnd

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController.preEventStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController.previousEventState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext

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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "addProgressionListener", 
    "addVisitedMap", 
    "forceUpdateProgressData", 
    "getAlertBlock", 
    "getModeSettings", 
    "getPrevBattlesPlayed", 
    "getProgressionData", 
    "getProgressionRestartTime", 
    "getUnseenItemsCount", 
    "handleSurveyCompleted", 
    "isActive", 
    "isEnabled", 
    "isMapVisited", 
    "isMapboxMode", 
    "isMapboxPrbActive", 
    "onMapboxSurveyCompleted", 
    "onMapboxSurveyShown", 
    "onPrimeTimeStatusUpdated", 
    "removeProgressionListener", 
    "selectMapboxBattle", 
    "setPrevBattlesPlayed", 
    "showMapboxInfoPage", 
    "showSurvey", 
    "surveyManager"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController.addProgressionListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2859, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController.addVisitedMap

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mapName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2887, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController.forceUpdateProgressData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2895, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2899, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController.getPrevBattlesPlayed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2911, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController.getProgressionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController.getProgressionRestartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2907, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController.getUnseenItemsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2915, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController.handleSurveyCompleted

- Kind: method
- Signature: (self, surveyData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "surveyData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2919, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2871, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2867, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController.isMapVisited

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mapName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2883, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController.isMapboxMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2875, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController.isMapboxPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2879, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController.removeProgressionListener

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2863, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController.selectMapboxBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController.setPrevBattlesPlayed

- Kind: method
- Signature: (self, numBattles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "numBattles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController.showMapboxInfoPage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2931, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController.showSurvey

- Kind: method
- Signature: (self, mapName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mapName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2935, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController.surveyManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "addMarathon", 
    "delMarathon", 
    "doesShowAnyMissionsTab", 
    "getFirstEnabledMarathon", 
    "getMarathon", 
    "getMarathons", 
    "getPrefix", 
    "getPrimaryMarathon", 
    "getQuestsData", 
    "getTokensData", 
    "getVisibleInPostBattleQuests", 
    "isAnyActive", 
    "onFlagUpdateNotify", 
    "onMarathonDataChanged", 
    "onVehicleReceived"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController.addMarathon

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1716, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController.delMarathon

- Kind: method
- Signature: (self, prefix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prefix"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController.doesShowAnyMissionsTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1749, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController.getFirstEnabledMarathon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1731, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController.getMarathon

- Kind: method
- Signature: (self, prefix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prefix"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1722, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController.getMarathons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1725, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController.getPrefix

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1734, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController.getPrimaryMarathon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1728, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController.getQuestsData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prefix", 
      "postfix"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController.getTokensData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prefix", 
      "postfix"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController.getVisibleInPostBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1737, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController.isAnyActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1746, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 80, 
  "attribute_names": [
    "awardWindowShouldBeShown", 
    "clearRankedWelcomeCallback", 
    "clearWebOpenPageCtx", 
    "doActionOnEntryPointClick", 
    "getAlertBlock", 
    "getAwardTypeByPoints", 
    "getBonusBattlesMultiplier", 
    "getClientBonusBattlesCount", 
    "getClientEfficiency", 
    "getClientEfficiencyDiff", 
    "getClientMaxRank", 
    "getClientRank", 
    "getClientSeasonInfo", 
    "getClientSeasonInfoUpdateTime", 
    "getClientShields", 
    "getCompensation", 
    "getCompletedYearQuest", 
    "getCurrentDivision", 
    "getCurrentPointToCrystalRate", 
    "getCurrentRank", 
    "getDailyBattleQuests", 
    "getDivision", 
    "getDivisions", 
    "getEntitlementEvents", 
    "getExpectedSeasons", 
    "getLeagueRewards", 
    "getMaxPossibleRank", 
    "getMaxRank", 
    "getQualificationQuests", 
    "getQuestsForRank", 
    "getRank", 
    "getRankChangeStatus", 
    "getRankDisplayInfoForBattle", 
    "getRankedWelcomeCallback", 
    "getRanksChain", 
    "getRanksChainExt", 
    "getRanksChanges", 
    "getRanksTops", 
    "getSoundManager", 
    "getStatsComposer", 
    "getSuitableVehicleLevels", 
    "getTotalQualificationBattles", 
    "getWebOpenPageCtx", 
    "getWebSeasonProvider", 
    "getYearAwardsPointsMap", 
    "getYearLBSize", 
    "getYearLBState", 
    "getYearRewardCount", 
    "getYearRewardPoints", 
    "getYearRewards", 
    "hasPrimeTimesNextDayLeft", 
    "hasPrimeTimesTotalLeft", 
    "hasSpecialSeason", 
    "hasSuitableVehicles", 
    "hasVehicleRankedBonus", 
    "isAccountMastered", 
    "isEnabled", 
    "isRankedPrbActive", 
    "isRankedShopEnabled", 
    "isSeasonRewarding", 
    "isSuitableVehicle", 
    "isUnset", 
    "isYearGap", 
    "isYearLBEnabled", 
    "isYearRewardEnabled", 
    "onEntitlementEvent", 
    "onGameModeStatusTick", 
    "onGameModeStatusUpdated", 
    "onKillWebOverlays", 
    "onSelectableRewardsChanged", 
    "onUpdated", 
    "onYearPointsChanges", 
    "runQuests", 
    "setRankedWelcomeCallback", 
    "showRankedAwardWindow", 
    "showRankedBattlePage", 
    "suitableVehicleIsAvailable", 
    "updateClientValues", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.awardWindowShouldBeShown

- Kind: method
- Signature: (self, rankChangeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankChangeInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1639, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.clearRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1646, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.clearWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.doActionOnEntryPointClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getAwardTypeByPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getBonusBattlesMultiplier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getClientBonusBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getClientEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getClientEfficiencyDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getClientMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getClientRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getClientSeasonInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getClientShields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getCompensation

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getCompletedYearQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1610, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getCurrentDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getCurrentPointToCrystalRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getCurrentRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getDivision

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getDivisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getEntitlementEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getExpectedSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getLeagueRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getMaxPossibleRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1451, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1458, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getQualificationQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quests"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1632, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getQuestsForRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getRankChangeStatus

- Kind: method
- Signature: (self, changeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "changeInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1472, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getRankDisplayInfoForBattle

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rankID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getRanksChain

- Kind: method
- Signature: (self, leftRequiredBorder, rightRequiredBorder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "leftRequiredBorder", 
      "rightRequiredBorder"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getRanksChainExt

- Kind: method
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "currentProgress", 
      "lastProgress", 
      "maxProgress", 
      "shields", 
      "lastShields", 
      "isBonusBattle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1516, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getRanksChanges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isLoser"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getRanksTops

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isLoser", 
      "stepDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1546, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getSoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1554, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getStatsComposer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getSuitableVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1568, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getTotalQualificationBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1624, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getWebSeasonProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getYearAwardsPointsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1581, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getYearLBSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getYearLBState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1596, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getYearRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getYearRewardPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1617, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getYearRewards

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "points"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.hasPrimeTimesTotalLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.hasSpecialSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.hasVehicleRankedBonus

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.isAccountMastered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.isRankedPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.isRankedShopEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.isSeasonRewarding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.isUnset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.isYearGap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.isYearLBEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.isYearRewardEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.runQuests

- Kind: method
- Signature: (self, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.setRankedWelcomeCallback

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.showRankedAwardWindow

- Kind: method
- Signature: (self, rankedInfo, questsProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rankedInfo", 
      "questsProgress"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1667, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.showRankedBattlePage

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.suitableVehicleIsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.updateClientValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1689, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 1277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "getQuestIdx", 
    "getQuestType", 
    "getWinbackBattlesCountLeft", 
    "hasWinbackOfferToken", 
    "isEnabled", 
    "isFinished", 
    "isModeAvailable", 
    "isProgressionAvailable", 
    "isPromoEnabled", 
    "isWinbackOfferToken", 
    "isWinbackQuest", 
    "onConfigUpdated", 
    "onStateUpdated", 
    "parseOfferToken", 
    "winbackConfig", 
    "winbackPromoURL", 
    "winbackQuests"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController.getQuestIdx

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4667, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController.getQuestType

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4671, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController.getWinbackBattlesCountLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController.hasWinbackOfferToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4683, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4647, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController.isModeAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController.isProgressionAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController.isPromoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController.isWinbackOfferToken

- Kind: method
- Signature: (self, offerToken)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "offerToken"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4679, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController.isWinbackQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "quest"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4659, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController.parseOfferToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 4663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController.winbackConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController.winbackPromoURL

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController.winbackQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ListDAAPIDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "getSelectedIdxHandler", 
    "pyGetSelectedIdx", 
    "pyRequestItemAt", 
    "pyRequestItemRange", 
    "pySortOn", 
    "refreshRandomItems", 
    "refreshSingleItem", 
    "sortOnHandler", 
    "sortedCollection"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ListDAAPIDataProvider.getSelectedIdxHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ListDAAPIDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ListDAAPIDataProvider.pyGetSelectedIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ListDAAPIDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ListDAAPIDataProvider.pyRequestItemAt

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ListDAAPIDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ListDAAPIDataProvider.pyRequestItemRange

- Kind: method
- Signature: (self, startIndex, endIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ListDAAPIDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "startIndex", 
      "endIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ListDAAPIDataProvider.pySortOn

- Kind: method
- Signature: (self, fields, order)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ListDAAPIDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fields", 
      "order"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ListDAAPIDataProvider.refreshRandomItems

- Kind: method
- Signature: (self, indexes, items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ListDAAPIDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "indexes", 
      "items"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ListDAAPIDataProvider.refreshSingleItem

- Kind: method
- Signature: (self, index, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ListDAAPIDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ListDAAPIDataProvider.sortOnHandler

- Kind: method
- Signature: (self, fieldName, options)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ListDAAPIDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fieldName", 
      "options"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/DAAPIDataProvider.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ListDAAPIDataProvider.sortedCollection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ListDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.LobbySubView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "setEnvironment"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.LobbySubView.setEnvironment

- Kind: method
- Signature: (self, app)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.LobbySubView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "app"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/__init__.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.LobbySubViewEnv

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MARATHONS_START_TAB_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MISSIONS_PAGE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MarathonPageSoundEnv

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_MissionView__battleMattersController", 
    "_MissionView__filter", 
    "_MissionView__onPremiumTypeChanged", 
    "_MissionView__onUnlocksUpdate", 
    "_MissionView__rankedController", 
    "_MissionView__spaceSwitchController", 
    "_MissionView__updateEvents", 
    "_appendBlockDataToResult", 
    "_dispose", 
    "_filterMissions", 
    "_getDummy", 
    "_getQuestFilteredCountFromBlockData", 
    "_getQuestTotalCountFromBlockData", 
    "_getViewQuestFilter", 
    "_onBattleMattersStateChanged", 
    "_onEventsUpdate", 
    "_populate", 
    "dummyClicked", 
    "eventsCache", 
    "gameSession", 
    "markVisited", 
    "openMissionDetailsView", 
    "setFilters"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView._MissionView__filter

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 902, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView._MissionView__onPremiumTypeChanged

- Kind: method
- Signature: (self, newAcctType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newAcctType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 912, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView._MissionView__onUnlocksUpdate

- Kind: method
- Signature: (self, unlocks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlocks"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 890, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView._MissionView__updateEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 895, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView._appendBlockDataToResult

- Kind: method
- Signature: (self, result, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "result", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView._filterMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 836, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView._getDummy

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 862, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView._getQuestFilteredCountFromBlockData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 859, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView._getQuestTotalCountFromBlockData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 856, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView._getViewQuestFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 909, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView._onBattleMattersStateChanged

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 887, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView._onEventsUpdate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 805, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView.dummyClicked

- Kind: method
- Signature: (self, clickType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clickType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView.markVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView.openMissionDetailsView

- Kind: method
- Signature: (self, eventID, blockID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventID", 
      "blockID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView.setFilters

- Kind: method
- Signature: (self, filterData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 779, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_MissionViewBase__notifyDataChanged", 
    "_dispose", 
    "_getBackground", 
    "_onDataChangedNotify", 
    "_onEventsUpdate", 
    "_populate", 
    "getCurrentQuestsCount", 
    "getSuitableEvents", 
    "getTotalQuestsCount", 
    "markVisited", 
    "setActive", 
    "setBuilder", 
    "setFilters"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsListViewBaseMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase._MissionViewBase__notifyDataChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 728, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase._getBackground

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 742, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase._onDataChangedNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 746, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase._onEventsUpdate

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 715, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase.getCurrentQuestsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 702, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase.getSuitableEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 705, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase.getTotalQuestsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 699, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase.markVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase.setActive

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase.setBuilder

- Kind: method
- Signature: (self, builder, filterData, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "builder", 
      "filterData", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 688, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase.setFilters

- Kind: method
- Signature: (self, filterData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filterData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 718, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsCategoriesSoundEnv

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ON_ACTIVATE", 
    "ON_DEACTIVATE", 
    "ON_FILTER_CHANGED", 
    "ON_FILTER_CLOSED", 
    "ON_GROUPS_DATA_CHANGED", 
    "ON_TAB_CHANGED", 
    "PAGE_INVALIDATE"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsEventsSoundEnv

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsListViewBaseMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "as_getDPS", 
    "as_scrollToItemS", 
    "openMissionDetailsView"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.MissionsViewBaseMeta.MissionsViewBaseMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsListViewBaseMeta.as_getDPS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsListViewBaseMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/MissionsListViewBaseMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsListViewBaseMeta.as_scrollToItemS

- Kind: method
- Signature: (self, idFieldName, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsListViewBaseMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "idFieldName", 
      "itemId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/MissionsListViewBaseMeta.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsListViewBaseMeta.openMissionDetailsView

- Kind: method
- Signature: (self, id, blockId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsListViewBaseMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "id", 
      "blockId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/MissionsListViewBaseMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_MissionsPage__VOICED_TABS", 
    "_MissionsPage__battleMattersController", 
    "_MissionsPage__battleMattersTabIsEnabled", 
    "_MissionsPage__changeSoundSpace", 
    "_MissionsPage__elenHasDisplayableEvents", 
    "_MissionsPage__eventStatusUpdated", 
    "_MissionsPage__filterApplied", 
    "_MissionsPage__fireTabChangedEvent", 
    "_MissionsPage__getHeaderTabData", 
    "_MissionsPage__getSuitableEvents", 
    "_MissionsPage__handleMissionsPageClose", 
    "_MissionsPage__limitedUIController", 
    "_MissionsPage__liveOpsWebEventsController", 
    "_MissionsPage__mapboxCtrl", 
    "_MissionsPage__onEventsVisited", 
    "_MissionsPage__onFilterChanged", 
    "_MissionsPage__onFilterClosed", 
    "_MissionsPage__onMarathonVehicleReceived", 
    "_MissionsPage__onPageUpdate", 
    "_MissionsPage__onPrimeTimeStatusUpdated", 
    "_MissionsPage__onWindowAccessibilityChanged", 
    "_MissionsPage__pageInvalidate", 
    "_MissionsPage__scrollToGroup", 
    "_MissionsPage__showFilter", 
    "_MissionsPage__showMarathonReward", 
    "_MissionsPage__tryOpenMissionDetails", 
    "_MissionsPage__updateFilterLabel", 
    "_MissionsPage__updateHeader", 
    "_MissionsPage__updateLiveOpsWebEventsTab", 
    "_MissionsPage__winbackController", 
    "_dispose", 
    "_initialize", 
    "_invalidate", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "currentTab", 
    "eventsCache", 
    "eventsController", 
    "getCurrentTabAlias", 
    "getDynamicSoundEnv", 
    "getFilterData", 
    "lobbyContext", 
    "marathonsCtrl", 
    "onClose", 
    "onTabSelected", 
    "resetFilters"
  ], 
  "bases": [
    "gui.Scaleform.daapi.LobbySubView", 
    "gui.Scaleform.daapi.view.meta.MissionsPageMeta.MissionsPageMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._MissionsPage__battleMattersTabIsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 632, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._MissionsPage__changeSoundSpace

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._MissionsPage__elenHasDisplayableEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 644, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._MissionsPage__eventStatusUpdated

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resetCurrentTab"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._MissionsPage__filterApplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._MissionsPage__fireTabChangedEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._MissionsPage__getHeaderTabData

- Kind: method
- Signature: (self, tabData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 517, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._MissionsPage__getSuitableEvents

- Kind: method
- Signature: (tab)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tab"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 636, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._MissionsPage__handleMissionsPageClose

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 426, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._MissionsPage__onEventsVisited

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "counters"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 456, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._MissionsPage__onFilterChanged

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._MissionsPage__onFilterClosed

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._MissionsPage__onMarathonVehicleReceived

- Kind: method
- Signature: (self, prefix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prefix"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._MissionsPage__onPageUpdate

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._MissionsPage__onPrimeTimeStatusUpdated

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 405, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._MissionsPage__onWindowAccessibilityChanged

- Kind: method
- Signature: (self, isAccessible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isAccessible"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._MissionsPage__pageInvalidate

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._MissionsPage__scrollToGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._MissionsPage__showFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 665, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._MissionsPage__showMarathonReward

- Kind: method
- Signature: (self, isAccessible, prefix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isAccessible", 
      "prefix"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._MissionsPage__tryOpenMissionDetails

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._MissionsPage__updateFilterLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 460, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._MissionsPage__updateHeader

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "updateTabsDataProvider"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._MissionsPage__updateLiveOpsWebEventsTab

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 483, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._initialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._invalidate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewPy", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage.currentTab

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage.getCurrentTabAlias

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage.getDynamicSoundEnv

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage.getFilterData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage.onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage.onTabSelected

- Kind: method
- Signature: (self, alias, prefix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "alias", 
      "prefix"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage.resetFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPageMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "as_blinkFilterCounterS", 
    "as_setTabsCounterDataS", 
    "as_setTabsDataProviderS", 
    "as_showBattleMattersAnimationS", 
    "as_showFilterCounterS", 
    "as_showFilterS", 
    "onClose", 
    "onTabSelected", 
    "resetFilters"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPageMeta.as_blinkFilterCounterS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPageMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/MissionsPageMeta.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPageMeta.as_setTabsCounterDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPageMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/MissionsPageMeta.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPageMeta.as_setTabsDataProviderS

- Kind: method
- Signature: (self, dataProvider)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPageMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataProvider"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/MissionsPageMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPageMeta.as_showBattleMattersAnimationS

- Kind: method
- Signature: (self, animPath, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPageMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "animPath", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/MissionsPageMeta.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPageMeta.as_showFilterCounterS

- Kind: method
- Signature: (self, countText, isFilterApplied)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPageMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "countText", 
      "isFilterApplied"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/MissionsPageMeta.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPageMeta.as_showFilterS

- Kind: method
- Signature: (self, visible, topShadowVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPageMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "visible", 
      "topShadowVisible"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/MissionsPageMeta.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPageMeta.onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPageMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/MissionsPageMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPageMeta.onTabSelected

- Kind: method
- Signature: (self, alias, prefix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPageMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "alias", 
      "prefix"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/MissionsPageMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPageMeta.resetFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPageMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/MissionsPageMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPremiumSoundEnv

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.sounds.ambients.SoundEnv"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.QUESTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1726, 
  "attribute_names": [
    "ACTION_AUTO_BERTHSPRICES", 
    "ACTION_AUTO_CALENDAR", 
    "ACTION_AUTO_CHANGEROLECOST", 
    "ACTION_AUTO_CLANCREATIONCOST", 
    "ACTION_AUTO_CREDITSDROPSKILLSCOST", 
    "ACTION_AUTO_CREDITSTANKMANCOST", 
    "ACTION_AUTO_DROPSKILLS_MIXED", 
    "ACTION_AUTO_EQUIPMENT_CREDITSPRICEMULTIPLIER", 
    "ACTION_AUTO_EQUIPMENT_GOLDPRICEMULTIPLIER", 
    "ACTION_AUTO_EQUIPMENT_MIXED", 
    "ACTION_AUTO_EXCHANGERATE", 
    "ACTION_AUTO_FEMALEPASSPORTCHANGECOST", 
    "ACTION_AUTO_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_AUTO_FREEXPTOTMANXPRATE", 
    "ACTION_AUTO_GOLDDROPSKILLSCOST", 
    "ACTION_AUTO_GOLDTANKMANCOST", 
    "ACTION_AUTO_MUL_EQUIPMENTPRICE", 
    "ACTION_AUTO_MUL_EQUIPMENTPRICEALL", 
    "ACTION_AUTO_MUL_GOODIEPRICE", 
    "ACTION_AUTO_MUL_GOODIEPRICEALL", 
    "ACTION_AUTO_MUL_OPTIONALDEVICEPRICE", 
    "ACTION_AUTO_MUL_OPTIONALDEVICEPRICEALL", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICE", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICEALL", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICEBYTAG", 
    "ACTION_AUTO_MUL_SHELLPRICE", 
    "ACTION_AUTO_MUL_SHELLPRICEALL", 
    "ACTION_AUTO_PAIDREMOVALCOST", 
    "ACTION_AUTO_PASSPORTCHANGECOST", 
    "ACTION_AUTO_PREMIUMPACKET14COST", 
    "ACTION_AUTO_PREMIUMPACKET180COST", 
    "ACTION_AUTO_PREMIUMPACKET1COST", 
    "ACTION_AUTO_PREMIUMPACKET30COST", 
    "ACTION_AUTO_PREMIUMPACKET360COST", 
    "ACTION_AUTO_PREMIUMPACKET3COST", 
    "ACTION_AUTO_PREMIUMPACKET7COST", 
    "ACTION_AUTO_PREMIUMPACKET90COST", 
    "ACTION_AUTO_SET_EQUIPMENTPRICE", 
    "ACTION_AUTO_SET_GOODIEPRICE", 
    "ACTION_AUTO_SET_OPTIONALDEVICEPRICE", 
    "ACTION_AUTO_SET_PRICEGROUPPRICE", 
    "ACTION_AUTO_SET_SHELLPRICE", 
    "ACTION_AUTO_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_AUTO_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_AUTO_SHELL_MIXED", 
    "ACTION_AUTO_SLOTSPRICES", 
    "ACTION_AUTO_TANKMEN_MIXED", 
    "ACTION_AUTO_TRADEINSELLPRICEFACTOR", 
    "ACTION_AUTO_VEHICLEBUYPRICE", 
    "ACTION_AUTO_VEHICLERENTPRICE", 
    "ACTION_AUTO_WINXPFACTORMODE_ALWAYS", 
    "ACTION_AUTO_WINXPFACTORMODE_DAILY", 
    "ACTION_BOOSTER_BOOSTER_CREDITS", 
    "ACTION_BOOSTER_BOOSTER_CREW_XP", 
    "ACTION_BOOSTER_BOOSTER_FREE_XP", 
    "ACTION_BOOSTER_BOOSTER_REPAIR", 
    "ACTION_BOOSTER_BOOSTER_XP", 
    "ACTION_BUTTON_BERTHSPRICES", 
    "ACTION_BUTTON_CALENDAR", 
    "ACTION_BUTTON_CHANGEROLECOST", 
    "ACTION_BUTTON_CLANCREATIONCOST", 
    "ACTION_BUTTON_CREDITSDROPSKILLSCOST", 
    "ACTION_BUTTON_CREDITSTANKMANCOST", 
    "ACTION_BUTTON_DROPSKILLS_MIXED", 
    "ACTION_BUTTON_EQUIPMENT_CREDITSPRICEMULTIPLIER", 
    "ACTION_BUTTON_EQUIPMENT_GOLDPRICEMULTIPLIER", 
    "ACTION_BUTTON_EQUIPMENT_MIXED", 
    "ACTION_BUTTON_EXCHANGERATE", 
    "ACTION_BUTTON_FEMALEPASSPORTCHANGECOST", 
    "ACTION_BUTTON_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_BUTTON_FREEXPTOTMANXPRATE", 
    "ACTION_BUTTON_GOLDDROPSKILLSCOST", 
    "ACTION_BUTTON_GOLDTANKMANCOST", 
    "ACTION_BUTTON_MUL_EQUIPMENTPRICE", 
    "ACTION_BUTTON_MUL_GOODIEPRICE", 
    "ACTION_BUTTON_MUL_GOODIEPRICEALL", 
    "ACTION_BUTTON_MUL_OPTIONALDEVICEPRICE", 
    "ACTION_BUTTON_MUL_OPTIONALDEVICEPRICEALL", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICE", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICEALL", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICEBYTAG", 
    "ACTION_BUTTON_MUL_SHELLPRICE", 
    "ACTION_BUTTON_PAIDREMOVALCOST", 
    "ACTION_BUTTON_PASSPORTCHANGECOST", 
    "ACTION_BUTTON_PREMIUMPACKET_CONTINUE", 
    "ACTION_BUTTON_PREMIUMPACKET_NEW", 
    "ACTION_BUTTON_SET_EQUIPMENTPRICE", 
    "ACTION_BUTTON_SET_GOODIEPRICE", 
    "ACTION_BUTTON_SET_OPTIONALDEVICEPRICE", 
    "ACTION_BUTTON_SET_PRICEGROUPPRICE", 
    "ACTION_BUTTON_SET_SHELLPRICE", 
    "ACTION_BUTTON_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_BUTTON_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_BUTTON_SHELL_MIXED", 
    "ACTION_BUTTON_SLOTSPRICES", 
    "ACTION_BUTTON_TANKMEN_MIXED", 
    "ACTION_BUTTON_TRADEINSELLPRICEFACTOR", 
    "ACTION_BUTTON_VEHICLEBUYPRICE", 
    "ACTION_BUTTON_VEHICLERENTPRICE", 
    "ACTION_BUTTON_WINXPFACTORMODE_ALWAYS", 
    "ACTION_BUTTON_WINXPFACTORMODE_DAILY", 
    "ACTION_CHAIN_HINT_CAMOUFLAGES", 
    "ACTION_CHAIN_HINT_CHANGEDOCUMENTS", 
    "ACTION_CHAIN_HINT_CHANGEROLEDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_CREWRETAININGDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_CREWRETRAINING", 
    "ACTION_CHAIN_HINT_CUSTOMIZATION", 
    "ACTION_CHAIN_HINT_DROPSKILLS", 
    "ACTION_CHAIN_HINT_EMBLEMS", 
    "ACTION_CHAIN_HINT_INSCRIPTIONS", 
    "ACTION_CHAIN_HINT_OPENCREWBOOKS", 
    "ACTION_CHAIN_HINT_OPENPERSONALCASE", 
    "ACTION_CHAIN_HINT_PREMDAYS", 
    "ACTION_CHAIN_HINT_REMOVALCOST", 
    "ACTION_CHAIN_HINT_RETRAININGDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_SHELLSPRICE", 
    "ACTION_CHAIN_HINT_WINXPFACTORMODE", 
    "ACTION_COMINGSOON_LABEL", 
    "ACTION_COMINGSOON_TIME", 
    "ACTION_DISCOUNT_DISCOUNTTEXT", 
    "ACTION_DISCOUNT_DISCOUNTUPTOTEXT", 
    "ACTION_DISCOUNT_MODIFIER", 
    "ACTION_DISCOUNT_MORE", 
    "ACTION_DISCOUNT_PERCENT", 
    "ACTION_DISCOUNT_TRADEINLABELTEXT", 
    "ACTION_DISCOUNT_XP", 
    "ACTION_EMPTY_BTNLABEL", 
    "ACTION_EMPTY_INFO", 
    "ACTION_ENUM", 
    "ACTION_EXCHANGERATE_GOLD2CREDIT", 
    "ACTION_FULL_BERTHSPRICES", 
    "ACTION_FULL_CALENDAR", 
    "ACTION_FULL_CHANGEROLECOST", 
    "ACTION_FULL_CLANCREATIONCOST", 
    "ACTION_FULL_CREDITSDROPSKILLSCOST", 
    "ACTION_FULL_CREDITSTANKMANCOST", 
    "ACTION_FULL_DROPSKILLS_MIXED", 
    "ACTION_FULL_EXCHANGERATE", 
    "ACTION_FULL_FEMALEPASSPORTCHANGECOST", 
    "ACTION_FULL_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_FULL_FREEXPTOTMANXPRATE", 
    "ACTION_FULL_GOLDDROPSKILLSCOST", 
    "ACTION_FULL_GOLDTANKMANCOST", 
    "ACTION_FULL_MUL_SHELLPRICE", 
    "ACTION_FULL_PAIDREMOVALCOST", 
    "ACTION_FULL_PASSPORTCHANGECOST", 
    "ACTION_FULL_PREMIUMPACKET14COST", 
    "ACTION_FULL_PREMIUMPACKET180COST", 
    "ACTION_FULL_PREMIUMPACKET1COST", 
    "ACTION_FULL_PREMIUMPACKET30COST", 
    "ACTION_FULL_PREMIUMPACKET360COST", 
    "ACTION_FULL_PREMIUMPACKET3COST", 
    "ACTION_FULL_PREMIUMPACKET7COST", 
    "ACTION_FULL_PREMIUMPACKET90COST", 
    "ACTION_FULL_SET_SHELLPRICE", 
    "ACTION_FULL_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_FULL_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_FULL_SHELL_MIXED", 
    "ACTION_FULL_SLOTSPRICES", 
    "ACTION_FULL_TANKMEN_MIXED", 
    "ACTION_FULL_TRADEINSELLPRICEFACTOR", 
    "ACTION_FULL_VEHICLEBUYPRICE", 
    "ACTION_FULL_VEHICLERENTPRICE", 
    "ACTION_FULL_WINXPFACTORMODE_ALWAYS", 
    "ACTION_FULL_WINXPFACTORMODE_DAILY", 
    "ACTION_HERO_FULL_BERTHSPRICES", 
    "ACTION_HERO_FULL_CALENDAR", 
    "ACTION_HERO_FULL_CHANGEROLECOST", 
    "ACTION_HERO_FULL_CLANCREATIONCOST", 
    "ACTION_HERO_FULL_CREDITSDROPSKILLSCOST", 
    "ACTION_HERO_FULL_DROPSKILLS_MIXED", 
    "ACTION_HERO_FULL_EXCHANGERATE", 
    "ACTION_HERO_FULL_FEMALEPASSPORTCHANGECOST", 
    "ACTION_HERO_FULL_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_HERO_FULL_FREEXPTOTMANXPRATE", 
    "ACTION_HERO_FULL_GOLDDROPSKILLSCOST", 
    "ACTION_HERO_FULL_MUL_SHELLPRICE", 
    "ACTION_HERO_FULL_PAIDREMOVALCOST", 
    "ACTION_HERO_FULL_PASSPORTCHANGECOST", 
    "ACTION_HERO_FULL_PREMIUMPACKET14COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET180COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET1COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET30COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET360COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET3COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET7COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET90COST", 
    "ACTION_HERO_FULL_SET_SHELLPRICE", 
    "ACTION_HERO_FULL_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_HERO_FULL_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_HERO_FULL_SHELL_MIXED", 
    "ACTION_HERO_FULL_SLOTSPRICES", 
    "ACTION_HERO_FULL_TANKMEN_MIXED", 
    "ACTION_HERO_FULL_TRADEINSELLPRICEFACTOR", 
    "ACTION_LABEL_BATTLEQUESTS", 
    "ACTION_MORE_TYPE_CUSTOMIZATIONS", 
    "ACTION_MORE_TYPE_EQUIPMENT", 
    "ACTION_MORE_TYPE_GOODIES", 
    "ACTION_MORE_TYPE_OPT

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.QUESTS.getActionDescription

- Kind: method
- Signature: (cls, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.QUESTS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "action"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/QUESTS.py", 
    "first_line": 2302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.QUESTS.getAddBottomVehType

- Kind: method
- Signature: (cls, alliance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.QUESTS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "alliance"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/QUESTS.py", 
    "first_line": 2322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.QUESTS.getBonusName

- Kind: method
- Signature: (cls, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.QUESTS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/QUESTS.py", 
    "first_line": 2292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.QUESTS.getDetailsDossier

- Kind: method
- Signature: (cls, battleTypeName, keyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.QUESTS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "battleTypeName", 
      "keyName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/QUESTS.py", 
    "first_line": 2312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.QUESTS.getTokenTitle

- Kind: method
- Signature: (cls, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.QUESTS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "style"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/QUESTS.py", 
    "first_line": 2282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.QUESTS_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 46, 
  "attribute_names": [
    "BATTLE_MATTERS_VIEW_LINKAGE", 
    "BATTLE_MATTERS_VIEW_PY_ALIAS", 
    "CURRENT_VEHICLE_MISSIONS_VIEW_LINKAGE", 
    "CURRENT_VEHICLE_MISSIONS_VIEW_PY_ALIAS", 
    "EMPTY", 
    "FALLOUT_TILE_CHAINS_VIEW_ALIAS", 
    "FIRST_RUN", 
    "FREE_SLOTS_AND_FREE_QUESTS", 
    "LIVE_OPS_WEB_EVENTS_VIEW_LINKAGE", 
    "LIVE_OPS_WEB_EVENTS_VIEW_PY_ALIAS", 
    "MAPBOX_VIEW_LINKAGE", 
    "MAPBOX_VIEW_PY_ALIAS", 
    "MISSIONS_CATEGORIES_VIEW_LINKAGE", 
    "MISSIONS_CATEGORIES_VIEW_PY_ALIAS", 
    "MISSIONS_EVENT_BOARDS_BODY_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_CARD_RENDERER_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_HEADER_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_VIEW_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_VIEW_PY_ALIAS", 
    "MISSIONS_FILTER_POPOVER_ALIAS", 
    "MISSIONS_GOLD_HEADER_LINKAGE", 
    "MISSIONS_GROUPED_VIEW_LINKAGE", 
    "MISSIONS_GROUPED_VIEW_PY_ALIAS", 
    "MISSIONS_MARATHON_VIEW_LINKAGE", 
    "MISSIONS_MARATHON_VIEW_PY_ALIAS", 
    "MISSIONS_PREMIUM_BODY_LINKAGE", 
    "MISSIONS_PREMIUM_HEADER_LINKAGE", 
    "MISSIONS_PREMIUM_VIEW_LINKAGE", 
    "MISSIONS_PREMIUM_VIEW_PY_ALIAS", 
    "MISSIONS_TOKEN_POPOVER_ALIAS", 
    "MISSIONS_VEHICLE_SELECTOR_ALIAS", 
    "MISSIONS_VEHICLE_SELECTOR_LINKAGE", 
    "MISSIONS_VIEW_PY_ALIASES", 
    "MISSION_CARD_RENDERER_LINKAGE", 
    "MISSION_PACK_CATEGORY_HEADER_LINKAGE", 
    "MISSION_PACK_CURRENT_VEHICLE_HEADER_LINKAGE", 
    "MISSION_PACK_MARATHON_BODY_LINKAGE", 
    "MISSION_PACK_MARATHON_HEADER_LINKAGE", 
    "NEED_RECEIVED_AWARD", 
    "RENDERER_TYPE_BLOCK_TITLE", 
    "RENDERER_TYPE_QUEST", 
    "SEASON_VIEW_TAB_FALLOUT", 
    "SEASON_VIEW_TAB_RANDOM", 
    "SLOTS_COUNT", 
    "VEHICLE_SELECTOR_CAROUSEL_ALIAS", 
    "VEHICLE_SELECTOR_CAROUSEL_LINKAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29813, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACH

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.boosterBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45813, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.boosterIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45803, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.boosterQualitySourcePath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45843, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.boosterTTBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45833, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.get128ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.get128DecorConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45983, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.get90ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45963, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getAlliance17x19Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getAlliance32x32Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getAlliance32x32InactiveIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getAlliance54x54Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getAllianceGoldIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getAllianceIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getAwardBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45993, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getAwardsCarouselIcon

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45893, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getBadgeHighlightIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45953, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45943, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getBadgeStripIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46003, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getBlueprintFragment

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "iconName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getBlueprintTooltipLayout

- Kind: method
- Signature: (cls, totalParts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "totalParts"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46643, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getBonusHighlight

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getBonusOverlay

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getBusterSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getColorSettingsFilterImage

- Kind: method
- Signature: (cls, filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "filterName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46573, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getContactStatusIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45933, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getCrewBookIcon

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "iconName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getCustomActionImage

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "itemTypeName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getCustomizationIcon

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getDefaultLeagueIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getEpicAchievementIcon

- Kind: method
- Signature: (cls, size, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Kind: method
- Signature: (cls, tipNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tipNum"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getEventBoardBadgesGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "groupNumber"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getEventBoardBattleNum

- Kind: method
- Signature: (cls, cardinality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "cardinality"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getEventBoardBg

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getEventBoardGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "groupNumber"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getEventBoardIcon

- Kind: method
- Signature: (cls, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "icon"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getEventBoardNationFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getEventBoardNationTankFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getEventBoardPlace

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "number"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getEventBoardRating

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getEventBoardSignificative

- Kind: method
- Signature: (cls, param, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "param", 
      "method"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getEventBoardTank

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getEventBoardVehicleClass

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getEventBoardVehicleLevel

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getExchangeRateBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getFilterLevel

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getFilterNation

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getFilterVehicleType

- Kind: method
- Signature: (cls, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getFreesSheetImg

- Kind: method
- Signature: (cls, branchID, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "branchID", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getItemBonus16x16

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46513, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getItemBonus42x42

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getLevelIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46613, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getLootBoxBonusIcon

- Kind: method
- Signature: (cls, size, lootBoxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "lootBoxType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45913, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getMapPath

- Kind: method
- Signature: (cls, geometryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "geometryName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46053, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getMasteryLevel

- Kind: method
- Signature: (cls, masteryLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "masteryLevel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46673, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getNationEmblemIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getParamsTooltipIcon

- Kind: method
- Signature: (cls, iconType, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "iconType", 
      "iconName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getPawnedSheetImg

- Kind: method
- Signature: (cls, branchID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "branchID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getPersonalMissionOperation

- Kind: method
- Signature: (cls, id, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "id", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getPersonalMissionOperationImage

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getPersonalMissionOperationState

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getPersonalMissionOperationTile

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getPersonalMissionVehicleAwardImage

- Kind: method
- Signature: (cls, size, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getPersonalMissionVehicleImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getPersonalMissionVehiclePathsImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getPersonalMissionVehicleSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getPrebattleConditionIcon

- Kind: method
- Signature: (cls, conditionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "conditionName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getPremiumBonusesSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "size", 
      "type", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46073, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getQuestDecoration

- Kind: method
- Signature: (cls, decorationId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "decorationId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46043, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getRentVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46093, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getResource

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "style"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46023, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getSeasonBGImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46583, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getSeasonImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getSeasonShineImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getSpecialIcon

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46633, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getTokenImage

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "style"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46013, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getTokenUndefinedImage

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46033, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getTooltipFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getTradeInNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46683, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getUniqueVehicleAwardIcon

- Kind: method
- Signature: (cls, size, vehName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "vehName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getVehicleTypeBigIcon

- Kind: method
- Signature: (cls, type, isElite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "type", 
      "isElite"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45783, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getVehicleTypeVPanelIconPath

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.hasPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "size", 
      "type", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.maps_icons_battleloading_tips

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.maps_icons_quests_tiles

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.maps_icons_vehicletypes_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.maps_icons_vehicletypes_gold

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.pingStatusIcon

- Kind: method
- Signature: (cls, status, color_blind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "status", 
      "color_blind"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.questsStateIconOutline

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.vehicleTypeInactiveOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45883, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.vehicleTypeOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45863, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.vehicleTypeSilverOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.SFViewLoadParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.SFViewLoadParams.uiImpl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.SFViewLoadParams"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.TASKS_SOUND_SPACE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "entranceStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "exitStates", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "persistentSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "stoppableSounds", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "priorities", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "autoStart", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "enterEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "exitEvent", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "parentSpace", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "sound_gui_manager.CommonSoundSpaceSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.TabData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TabData(alias, linkage, tooltip, tooltipDisabled, label, prefix)

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "alias", 
    "label", 
    "linkage", 
    "prefix", 
    "tooltip", 
    "tooltipDisabled"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.TabData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.TabData", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.TabData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TabData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.TabData", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.TabData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TabData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.TabData", 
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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.TabData.alias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.TabData"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.TabData.label

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.TabData"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.TabData.linkage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.TabData"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.TabData.prefix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.TabData"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.TabData.tooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.TabData"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.TabData.tooltipDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.TabData"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.VIEW_ALIAS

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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page._GroupedQuestsProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "buildList", 
    "clear", 
    "collection", 
    "emptyItem", 
    "fini", 
    "getItemIndexHandler"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.ListDAAPIDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page._GroupedQuestsProvider.buildList

- Kind: method
- Signature: (self, dpList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page._GroupedQuestsProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dpList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 1014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page._GroupedQuestsProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page._GroupedQuestsProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 1027, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page._GroupedQuestsProvider.collection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page._GroupedQuestsProvider"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page._GroupedQuestsProvider.emptyItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page._GroupedQuestsProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page._GroupedQuestsProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page._GroupedQuestsProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 1010, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page._GroupedQuestsProvider.getItemIndexHandler

- Kind: method
- Signature: (self, fieldName, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_page._GroupedQuestsProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fieldName", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 1021, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page._ms

- Kind: function
- Signature: (key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "key"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/i18n.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.adisp_process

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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.adispasync

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "func", 
      "cbname", 
      "cbwrapper"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "callback", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.checkEventExist

- Kind: function
- Signature: (method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "method"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/event_helpers.py", 
    "first_line": 963, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.g_clientUpdateManager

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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.getMarathons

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
    "filename": "scripts/client/gui/marathon/marathon_event_controller.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.getTypeOfCompactDescr

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "compactDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.hideMissionDetails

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
    "filename": "scripts/client/gui/server_events/events_dispatcher.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.isBattleMattersQuestID

- Kind: function
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_helpers.py", 
    "first_line": 466, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.marathon

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "_data", 
      "type": "gui.marathon.example_marathon.ExampleMarathon"
    }, 
    {
      "name": "_remainingPackedRewards", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_remainingRewards", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_resource", 
      "type": "gui.marathon.marathon_resource_manager.MarathonResourceManager"
    }
  ], 
  "class": "gui.marathon.example_marathon.ExampleMarathonEvent"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.marathonIndex

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.namedtuple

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
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.setHideDoneFilter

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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/missions/regular/missions_page.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.showHangar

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
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.showMissionDetails

- Kind: function
- Signature: (missionID, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "missionID", 
      "groupID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/events_dispatcher.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.viewitems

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
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.viewvalues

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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.wg_async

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
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.wg_await

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "future", 
      "timeout"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 81, 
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

- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.BUTTON_LINKAGES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.BattleMattersSoundEnv — INHERITS → gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ElenMissionView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ElenMissionView._ElenMissionView__updateEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ElenMissionView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ElenMissionView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ElenMissionView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ElenMissionView._onEventsUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ElenMissionView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ElenMissionView._onEventsUpdateAsync (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ElenMissionView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ElenMissionView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ElenMissionView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ElenMissionView._setMaintenance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ElenMissionView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ElenMissionView.onInventoryUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ElenMissionView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ElenMissionView.openMissionDetailsView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ElenMissionView — INHERITS → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.GuiGlobalSpaceID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader.attachCursor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader.changeSpace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader.createBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader.createLobby (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader.detachCursor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader.getApp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader.handleKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader.showLobby (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader.syncCursor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.getBattleMattersQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.getCompensationBattleMattersQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.getCompletedBattleMattersQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.getCompletedBattleMattersQuestsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.getCountBattleMattersQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.getCurrentQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.getDelayedRewardCurrencyToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.getDelayedRewardToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.getFinalQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.getIntermediateQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.getNotCompletedBattleMattersQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.getQuestByIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.getQuestProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.getQuestsWithDelayedReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.getRegularBattleMattersQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.getSelectedVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.hasAccessToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.hasDelayedRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.hasDelayedRewardsInQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.hasLinkedIntermediateQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.isBattleMattersQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.isBattleMattersQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.isCompensationBattleMattersQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.isCompensationBattleMattersQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.isFinalQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.isFinished (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.isIntermediateBattleMattersQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.isIntermediateBattleMattersQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.isPaused (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.isRegularBattleMattersQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.isRegularBattleMattersQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.showAwardView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController.progressWatcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IBattleMattersController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController.cleanEventsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController.getEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController.getEventsSettingsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController.getHangarFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController.getHangarFlagData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController.getLeaderboard (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController.getMyEventsTopData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController.getMyLeaderboardInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController.getPlayerEventsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController.getPlayerProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController.hasEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController.isElenQuestsStatusWrong (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController.joinEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController.leaveEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController.updateHangarFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventBoardController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getItemAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getRentAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.isStarted (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.prefetcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.questsProgress (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController.getCurfewBlockTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController.getKickAtTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController.incBattlesCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController.battlesCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController.isAdult (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController.isParentControlActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController.isParentControlEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController.isPlayTimeBlock (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController.lastBanMsg (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController.sessionDuration (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController.sessionStartedAt (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IGameSessionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IHangarSpaceSwitchController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IHangarSpaceSwitchController.hangarSpaceUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IHangarSpaceSwitchController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IHangarSpaceSwitchController.lockHangarOverride (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IHangarSpaceSwitchController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController.completeAllRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController.completeAllRulesByTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController.completeRule (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController.isRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController.startObserve (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController.startObserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController.stopObserve (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController.stopObserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController.configVersion (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController.isEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController.isInited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController.isUserSettingsMayShow (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController.version (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILimitedUIController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController.canShowEventsTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController.canShowHangarEntryPoint (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController.getEventTabVisited (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController.getIsFirstEventEntry (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController.markEventEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController.markEventTabVisited (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController.eventConfig (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController.eventEnd (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController.eventStart (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController.eventState (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController.eventUniqueName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController.eventUrl (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController.isEntryPointSmall (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController.isHighQualityPreset (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController.postEventEnd (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController.preEventStart (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController.previousEventState (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILiveOpsWebEventsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController.addProgressionListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController.addVisitedMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController.forceUpdateProgressData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController.getModeSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController.getPrevBattlesPlayed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController.getProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController.getProgressionRestartTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController.getUnseenItemsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController.handleSurveyCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController.isMapVisited (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController.isMapboxMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController.isMapboxPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController.removeProgressionListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController.selectMapboxBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController.setPrevBattlesPlayed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController.showMapboxInfoPage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController.showSurvey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController.surveyManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMapboxController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController.addMarathon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController.delMarathon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController.doesShowAnyMissionsTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController.getFirstEnabledMarathon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController.getMarathon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController.getMarathons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController.getPrefix (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController.getPrimaryMarathon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController.getQuestsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController.getTokensData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController.getVisibleInPostBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController.isAnyActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IMarathonEventsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IRankedBattlesController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController.getQuestIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController.getQuestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController.getWinbackBattlesCountLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController.hasWinbackOfferToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController.isFinished (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController.isModeAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController.isProgressionAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController.isPromoEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController.isWinbackOfferToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController.isWinbackQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController.parseOfferToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController.winbackConfig (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController.winbackPromoURL (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController.winbackQuests (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.IWinbackController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ListDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ListDAAPIDataProvider.getSelectedIdxHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ListDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ListDAAPIDataProvider.pyGetSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ListDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ListDAAPIDataProvider.pyRequestItemAt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ListDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ListDAAPIDataProvider.pyRequestItemRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ListDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ListDAAPIDataProvider.pySortOn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ListDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ListDAAPIDataProvider.refreshRandomItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ListDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ListDAAPIDataProvider.refreshSingleItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ListDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ListDAAPIDataProvider.sortOnHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ListDAAPIDataProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ListDAAPIDataProvider.sortedCollection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.ListDAAPIDataProvider — INHERITS → gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.LobbySubViewEnv — INHERITS → gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.LobbySubView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.LobbySubView.setEnvironment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.LobbySubView — INHERITS → gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MarathonPageSoundEnv — INHERITS → gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase._MissionViewBase__notifyDataChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase._getBackground (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase._onDataChangedNotify (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase._onEventsUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase.getCurrentQuestsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase.getSuitableEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase.getTotalQuestsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase.markVisited (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase.setActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase.setBuilder (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase.setFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase — INHERITS → gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsListViewBaseMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView._MissionView__filter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView._MissionView__onPremiumTypeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView._MissionView__onUnlocksUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView._MissionView__updateEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView._appendBlockDataToResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView._filterMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView._getDummy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView._getQuestFilteredCountFromBlockData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView._getQuestTotalCountFromBlockData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView._getViewQuestFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView._onBattleMattersStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView._onEventsUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView.dummyClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView.markVisited (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView.openMissionDetailsView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView.setFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionView — INHERITS → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionViewBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsCategoriesSoundEnv — INHERITS → gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsEventsSoundEnv — INHERITS → gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsListViewBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsListViewBaseMeta.as_getDPS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsListViewBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsListViewBaseMeta.as_scrollToItemS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsListViewBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsListViewBaseMeta.openMissionDetailsView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsListViewBaseMeta — INHERITS → gui.Scaleform.daapi.view.meta.MissionsViewBaseMeta.MissionsViewBaseMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPageMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPageMeta.as_blinkFilterCounterS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPageMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPageMeta.as_setTabsCounterDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPageMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPageMeta.as_setTabsDataProviderS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPageMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPageMeta.as_showBattleMattersAnimationS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPageMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPageMeta.as_showFilterCounterS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPageMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPageMeta.as_showFilterS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPageMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPageMeta.onClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPageMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPageMeta.onTabSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPageMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPageMeta.resetFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPageMeta — INHERITS → gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._MissionsPage__battleMattersTabIsEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._MissionsPage__changeSoundSpace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._MissionsPage__elenHasDisplayableEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._MissionsPage__eventStatusUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._MissionsPage__filterApplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._MissionsPage__fireTabChangedEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._MissionsPage__getHeaderTabData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._MissionsPage__getSuitableEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._MissionsPage__handleMissionsPageClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._MissionsPage__onEventsVisited (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._MissionsPage__onFilterChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._MissionsPage__onFilterClosed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._MissionsPage__onMarathonVehicleReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._MissionsPage__onPageUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._MissionsPage__onPrimeTimeStatusUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._MissionsPage__onWindowAccessibilityChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._MissionsPage__pageInvalidate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._MissionsPage__scrollToGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._MissionsPage__showFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._MissionsPage__showMarathonReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._MissionsPage__tryOpenMissionDetails (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._MissionsPage__updateFilterLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._MissionsPage__updateHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._MissionsPage__updateLiveOpsWebEventsTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._invalidate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage.getCurrentTabAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage.getDynamicSoundEnv (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage.getFilterData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage.onClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage.onTabSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage.resetFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage.currentTab (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage — INHERITS → gui.Scaleform.daapi.LobbySubView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPage — INHERITS → gui.Scaleform.daapi.view.meta.MissionsPageMeta.MissionsPageMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.MissionsPremiumSoundEnv — INHERITS → gui.sounds.ambients.SoundEnv (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.QUESTS_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.QUESTS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.QUESTS.getActionDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.QUESTS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.QUESTS.getAddBottomVehType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.QUESTS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.QUESTS.getBonusName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.QUESTS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.QUESTS.getDetailsDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.QUESTS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.QUESTS.getTokenTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.QUESTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.RES_ICONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.SFViewLoadParams — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.SFViewLoadParams — INHERITS → gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.TabData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.TabData._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.TabData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.TabData._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.TabData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.TabData._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.TabData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.TabData.alias (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.TabData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.TabData.label (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.TabData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.TabData.linkage (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.TabData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.TabData.prefix (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.TabData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.TabData.tooltip (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.TabData — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.TabData.tooltipDisabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.TabData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page._GroupedQuestsProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page._GroupedQuestsProvider.buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page._GroupedQuestsProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page._GroupedQuestsProvider.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page._GroupedQuestsProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page._GroupedQuestsProvider.emptyItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page._GroupedQuestsProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page._GroupedQuestsProvider.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page._GroupedQuestsProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page._GroupedQuestsProvider.getItemIndexHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page._GroupedQuestsProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_page._GroupedQuestsProvider.collection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page._GroupedQuestsProvider — INHERITS → gui.Scaleform.framework.entities.DAAPIDataProvider.ListDAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page — EXPOSES_RUNTIME_INSTANCE → gui.marathon.example_marathon.ExampleMarathonEvent (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page — EXPOSES_RUNTIME_INSTANCE → sound_gui_manager.CommonSoundSpaceSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page — IMPORTS → Windowing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page — IMPORTS → gui.Scaleform.daapi.view.lobby.user_missions.missions_group_packers (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page — IMPORTS → gui.server_events.caches (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page — IMPORTS → gui.server_events.settings (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page — IMPORTS → typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_page — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:32:35Z | runtime_introspection | Read-only REPL inventory: 669 symbols and 661 relationships.
