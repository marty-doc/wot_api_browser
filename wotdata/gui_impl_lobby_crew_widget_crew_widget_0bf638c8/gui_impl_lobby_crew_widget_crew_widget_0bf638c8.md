# gui.impl.lobby.crew.widget.crew_widget runtime API

- Module: gui.impl.lobby.crew.widget.crew_widget
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:13Z
- Symbols: 472
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.widget.crew_widget

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 75, 
  "attribute_names": [
    "AccountSettings", 
    "BackportContextMenuWindow", 
    "BackportPopOverContent", 
    "BuildedMessage", 
    "ButtonType", 
    "CACHE_SYNC_REASON", 
    "CONTEXT_MENU_HANDLER_TYPE", 
    "CREW_BOOKS_VIEWED", 
    "CrewConstants", 
    "CrewHeaderTooltipView", 
    "CrewWidget", 
    "CrewWidgetModel", 
    "CrewWidgetSlotModel", 
    "DOG", 
    "EmptySkillTooltip", 
    "Event", 
    "GUI_ITEM_TYPE", 
    "Generator", 
    "IAppLoader", 
    "IGlobalListener", 
    "IItemsCache", 
    "IWotPlusController", 
    "IdleCrewBonusEnum", 
    "MAX_SKILL_LEVEL", 
    "NO_SLOT", 
    "NO_TANKMAN", 
    "NO_VEHICLE_ID", 
    "NamedTuple", 
    "OrderedDict", 
    "PyResAccessor", 
    "QuickTrainingCrewWidget", 
    "R", 
    "SKILL_EFFICIENCY_UNTRAINED", 
    "SkillLvlFormatter", 
    "SkillsTrainingCrewWidget", 
    "SlotSizeMode", 
    "SystemMessages", 
    "TOOLTIPS_CONSTANTS", 
    "TYPE_CHECKING", 
    "Tankman", 
    "ToggleState", 
    "TooltipConstants", 
    "VEHICLE_TAGS", 
    "VIEW_ALIAS", 
    "VehicleTmenXPAccelerator", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "backport", 
    "chain", 
    "checkForTags", 
    "createBackportTooltipContent", 
    "createContextMenuData", 
    "createPopOverData", 
    "crewBooksViewedCache", 
    "decorators", 
    "dependency", 
    "descriptor", 
    "g_clientUpdateManager", 
    "g_playerEvents", 
    "getIconResourceName", 
    "getLessMasteredIDX", 
    "getLowEfficiencyCrew", 
    "getSkillsLevelsForXp", 
    "getTankmanSkill", 
    "getTmanNewSkillCount", 
    "int2roman", 
    "isTagsSetOk", 
    "renewableSubscriptionsConfigSchema", 
    "setTmanBonusSkillsModel", 
    "setTmanMajorSkillsModel", 
    "setTmanSkillsModel", 
    "sortTankmanRoles", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings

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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.AccountSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.BackportContextMenuWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BackportContextMenuWindow__appLoader", 
    "_BackportContextMenuWindow__contextMenuData", 
    "_BackportContextMenuWindow__contextMenuHideHandler", 
    "_finalize", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.lobby.crew.widget.crew_widget.BackportContextMenuWindow._BackportContextMenuWindow__contextMenuHideHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.BackportContextMenuWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/backport/backport_context_menu.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.BackportContextMenuWindow._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.BackportContextMenuWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/backport/backport_context_menu.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.BackportContextMenuWindow._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.BackportContextMenuWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/backport/backport_context_menu.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.BackportPopOverContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_BackportPopOverContent__appLoader", 
    "_BackportPopOverContent__onPopOverDestroy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.PopOverViewImpl"
  ]
}

### gui.impl.lobby.crew.widget.crew_widget.BackportPopOverContent._BackportPopOverContent__onPopOverDestroy

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.BackportPopOverContent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/backport/backport_pop_over.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.BackportPopOverContent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.BackportPopOverContent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/backport/backport_pop_over.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.BackportPopOverContent._initialize

- Kind: method
- Signature: (self, alias, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.BackportPopOverContent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "alias", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/backport/backport_pop_over.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.BuildedMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

BuildedMessage(text, iconFrom, iconTo, vehFromCD, vehToCD)

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "iconFrom", 
    "iconTo", 
    "text", 
    "vehFromCD", 
    "vehToCD"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.crew.widget.crew_widget.BuildedMessage._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.BuildedMessage", 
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

### gui.impl.lobby.crew.widget.crew_widget.BuildedMessage._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new BuildedMessage object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.BuildedMessage", 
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

### gui.impl.lobby.crew.widget.crew_widget.BuildedMessage._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new BuildedMessage object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.BuildedMessage", 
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

### gui.impl.lobby.crew.widget.crew_widget.BuildedMessage.iconFrom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.BuildedMessage"
}

### gui.impl.lobby.crew.widget.crew_widget.BuildedMessage.iconTo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.BuildedMessage"
}

### gui.impl.lobby.crew.widget.crew_widget.BuildedMessage.text

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.BuildedMessage"
}

### gui.impl.lobby.crew.widget.crew_widget.BuildedMessage.vehFromCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.BuildedMessage"
}

### gui.impl.lobby.crew.widget.crew_widget.BuildedMessage.vehToCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.BuildedMessage"
}

### gui.impl.lobby.crew.widget.crew_widget.ButtonType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ACCELERATEDTRAINING", 
    "CREWBOOKS", 
    "CREWOPERATIONS", 
    "WOTPLUS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.crew.widget.crew_widget.CACHE_SYNC_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.widget.crew_widget.CONTEXT_MENU_HANDLER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 60, 
  "attribute_names": [
    "BASE_CLAN", 
    "BASE_USER", 
    "BATTLE_RESULTS_USER", 
    "BATTLE_ROYALE_VEHICLE", 
    "BLUEPRINT_VEHICLE", 
    "BR_BATTLE_RESULT_CONTEXT_MENU", 
    "CHANNEL_LIST", 
    "COMP_LEADERBOARD_USER", 
    "CONTACTS_GROUP", 
    "CREW_MEMBER", 
    "CREW_TANKMAN", 
    "CUSTOMIZATION_ITEM", 
    "CUSTOM_USER", 
    "FORT_BUILDING", 
    "PLAYER_CONTACTS", 
    "POST_PROGRESSION_VEHICLE", 
    "PREBATTLE_USER", 
    "PROFILE_VEHICLE", 
    "QT_CREW_MEMBER", 
    "RESEARCH_ITEM", 
    "RESEARCH_VEHICLE", 
    "SHOP", 
    "STORAGE_BLUEPRINTS_ITEM", 
    "STORAGE_BONS_ITEM", 
    "STORAGE_CREW_BOOKS_ITEM", 
    "STORAGE_CREW_BOOKS_NO_SALE_ITEM", 
    "STORAGE_CUSTOMZIZATION_ITEM", 
    "STORAGE_DEMOUNT_KIT_ITEM", 
    "STORAGE_EQUIPMENT_ITEM", 
    "STORAGE_FOR_SELL_ITEM", 
    "STORAGE_MENTORING_LICENSE_ITEM", 
    "STORAGE_MODULES_SHELLS_ITEM", 
    "STORAGE_OPTIONAL_DEVICE_ITEM", 
    "STORAGE_OPTIONAL_MODERNIZED_DEVICE_ITEM", 
    "STORAGE_RECERTIFICATION_FORM_ITEM", 
    "STORAGE_VEHICLES_REGULAR_ITEM", 
    "STORAGE_VEHICLES_RENTED_ITEM", 
    "STORAGE_VEHICLES_RESTORE_ITEM", 
    "STORE_VEHICLE", 
    "STRONGHOLD_USER", 
    "TANK_SETUP_BATTLE_ABILITY_ITEM", 
    "TANK_SETUP_BATTLE_ABILITY_SLOT", 
    "TANK_SETUP_BATTLE_BOOSTER_ITEM", 
    "TANK_SETUP_BATTLE_BOOSTER_SLOT", 
    "TANK_SETUP_CONSUMABLE_ITEM", 
    "TANK_SETUP_CONSUMABLE_SLOT", 
    "TANK_SETUP_HANGAR_BATTLE_ABILITY_SLOT", 
    "TANK_SETUP_HANGAR_BATTLE_BOOSTER_SLOT", 
    "TANK_SETUP_HANGAR_CONSUMABLE_SLOT", 
    "TANK_SETUP_HANGAR_OPTIONAL_DEVICE_SLOT", 
    "TANK_SETUP_HANGAR_SHELL_SLOT", 
    "TANK_SETUP_MODULE_ITEM", 
    "TANK_SETUP_OPTIONAL_DEVICE_ITEM", 
    "TANK_SETUP_OPTIONAL_DEVICE_SLOT", 
    "TANK_SETUP_SHELL_ITEM", 
    "TANK_SETUP_SHELL_SLOT", 
    "TECHNICAL_MAINTENANCE", 
    "UNIT_USER", 
    "VEHICLE", 
    "VEH_COMPARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.widget.crew_widget.CREW_BOOKS_VIEWED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.crew.widget.crew_widget.CrewConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "DONT_SHOW_LEVEL", 
    "MAX_BONUS_SKILLS_AMOUNT", 
    "MAX_FULL_SKILLS_FOR_DISCOUNT", 
    "MAX_MAJOR_SKILLS_AMOUNT", 
    "NEW_SKILL", 
    "NO_TANKMAN", 
    "SKILL_EFFICIENCY_MAX_LEVEL", 
    "SKILL_EFFICIENCY_UNTRAINED", 
    "SKILL_MAX_LEVEL", 
    "SKILL_MIN_LEVEL", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crew.widget.crew_widget.CrewConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewConstants", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/crew_constants.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewHeaderTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_itemsCache", 
    "_onLoading", 
    "_wotPlusCtrl", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.crew.widget.crew_widget.CrewHeaderTooltipView._onLoading

- Kind: method
- Signature: (self, idleCrewBonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewHeaderTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idleCrewBonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_header_tooltip_view.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewHeaderTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewHeaderTooltipView"
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 72, 
  "attribute_names": [
    "DEFAULT_SLOT_MODE", 
    "LAYOUT_DYN_ACCESSOR", 
    "PREBATTLE_TYPE_TO_SLOT_MODE", 
    "_CrewWidget__buildConfirmationMessage", 
    "_CrewWidget__checkDog", 
    "_CrewWidget__checkIsTankmanUpdated", 
    "_CrewWidget__currentSlotIdx", 
    "_CrewWidget__currentTankman", 
    "_CrewWidget__currentVehicle", 
    "_CrewWidget__currentViewID", 
    "_CrewWidget__fillSlotsList", 
    "_CrewWidget__fillVehicleInfo", 
    "_CrewWidget__findTmanData", 
    "_CrewWidget__getIdleCrewState", 
    "_CrewWidget__getSlotIdxByTankmanID", 
    "_CrewWidget__idleCrewXPUpdated", 
    "_CrewWidget__isButtonBarVisible", 
    "_CrewWidget__onAccelerateCrewTrainingConfirmed", 
    "_CrewWidget__onAcceleratedTrainingClick", 
    "_CrewWidget__onAccountSettingsChanging", 
    "_CrewWidget__onCacheResync", 
    "_CrewWidget__onChangeCrewClick", 
    "_CrewWidget__onCrewBooksClick", 
    "_CrewWidget__onDogMoreInfoClick", 
    "_CrewWidget__onVehicleDossierUpdate", 
    "_CrewWidget__onWotPlusClick", 
    "_CrewWidget__previousViewID", 
    "_CrewWidget__setSlotMode", 
    "_CrewWidget__toolTipMgr", 
    "_CrewWidget__updateCrewBooksAmount", 
    "_CrewWidget__updateCrewBooksDiscount", 
    "_CrewWidget__updateTankmen", 
    "_CrewWidget__updateWidgetModel", 
    "_CrewWidget__updateWidgetModelByTankman", 
    "_CrewWidget__updateWidgetModelByVehicle", 
    "_CrewWidget__updateWotPlusButtonModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillTankmanModel", 
    "_finalize", 
    "_getCallbacks", 
    "_getContextMenuType", 
    "_getEvents", 
    "_getLastSkillLevelFormat", 
    "_getTankmanSkillProgress", 
    "_onConfigModelUpdated", 
    "_onLoading", 
    "_onSlotClick", 
    "_updateButtonsBar", 
    "appLoader", 
    "createContextMenu", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "currentViewID", 
    "getSlotIdxByTankmanID", 
    "getWidgetData", 
    "itemsCache", 
    "onChangeCrewClick", 
    "onPrbEntitySwitched", 
    "onSlotClick", 
    "onSlotTrySelect", 
    "setCurrentViewID", 
    "updateDisableState", 
    "updateSlotIdx", 
    "updateTankmanId", 
    "updateVehicleInvID", 
    "updateVmSlotsData", 
    "viewModel", 
    "wotPlusCtrl"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__buildConfirmationMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 620, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__checkDog

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__checkIsTankmanUpdated

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__fillSlotsList

- Kind: method
- Signature: (self, vmSlotsList, lessMastered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vmSlotsList", 
      "lessMastered"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__fillVehicleInfo

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__findTmanData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__getIdleCrewState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 662, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__getSlotIdxByTankmanID

- Kind: method
- Signature: (self, tankmanID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankmanID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__idleCrewXPUpdated

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__onAccelerateCrewTrainingConfirmed

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__onAcceleratedTrainingClick

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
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

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__onAccountSettingsChanging

- Kind: method
- Signature: (self, key, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "_"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 474, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__onCacheResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__onChangeCrewClick

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__onCrewBooksClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__onDogMoreInfoClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 565, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__onVehicleDossierUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__onWotPlusClick

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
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

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__setSlotMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__updateCrewBooksAmount

- Kind: method
- Signature: (self, vmCrewBooks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vmCrewBooks"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 686, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__updateCrewBooksDiscount

- Kind: method
- Signature: (self, vmCrewBooks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vmCrewBooks"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 700, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__updateTankmen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__updateWidgetModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__updateWidgetModelByTankman

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__updateWidgetModelByVehicle

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vm"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__updateWotPlusButtonModel

- Kind: method
- Signature: (self, vmWotPlusButton)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vmWotPlusButton"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._fillTankmanModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vmTankman", 
      "tman", 
      "isLessMastered"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._getContextMenuType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._getLastSkillLevelFormat

- Kind: method
- Signature: (self, lastSkillLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lastSkillLevel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._getTankmanSkillProgress

- Kind: method
- Signature: (self, tman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tman"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._onConfigModelUpdated

- Kind: method
- Signature: (self, gpKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gpKey"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 468, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._onSlotClick

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget._updateButtonsBar

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vmButtonsBar", 
      "isCrewEmpty"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget.currentViewID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget.getSlotIdxByTankmanID

- Kind: method
- Signature: (self, tankmanID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankmanID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget.getWidgetData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget.setCurrentViewID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget.updateDisableState

- Kind: method
- Signature: (self, isDisabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDisabled"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget.updateSlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget.updateTankmanId

- Kind: method
- Signature: (self, tankmanID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankmanID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget.updateVehicleInvID

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleInvID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget.updateVmSlotsData

- Kind: method
- Signature: (self, vmSlotsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vmSlotsList"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidget.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_initialize", 
    "buttonsBar", 
    "getButtonsBarType", 
    "getCurrentLayoutID", 
    "getHasDog", 
    "getIsCrewLocked", 
    "getIsDisabled", 
    "getNation", 
    "getPreviousLayoutID", 
    "getSelectedSlotIdx", 
    "getSlotSizeMode", 
    "getSlots", 
    "getSlotsType", 
    "getVehicleName", 
    "getVehicleType", 
    "onChangeCrewClick", 
    "onDogMoreInfoClick", 
    "onSlotClick", 
    "setCurrentLayoutID", 
    "setHasDog", 
    "setIsCrewLocked", 
    "setIsDisabled", 
    "setNation", 
    "setPreviousLayoutID", 
    "setSelectedSlotIdx", 
    "setSlotSizeMode", 
    "setSlots", 
    "setVehicleName", 
    "setVehicleType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_widget_model.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.buttonsBar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel"
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getButtonsBarType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_widget_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getCurrentLayoutID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_widget_model.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getHasDog

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_widget_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getIsCrewLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_widget_model.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getIsDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_widget_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getNation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_widget_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getPreviousLayoutID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_widget_model.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getSelectedSlotIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_widget_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getSlotSizeMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_widget_model.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_widget_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getSlotsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_widget_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getVehicleName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_widget_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getVehicleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_widget_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.setCurrentLayoutID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_widget_model.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.setHasDog

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_widget_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.setIsCrewLocked

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_widget_model.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.setIsDisabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_widget_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.setNation

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_widget_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.setPreviousLayoutID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_widget_model.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.setSelectedSlotIdx

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_widget_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.setSlotSizeMode

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_widget_model.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.setSlots

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_widget_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.setVehicleName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_widget_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.setVehicleType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_widget_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_initialize", 
    "getRoles", 
    "getRolesType", 
    "getSlotIdx", 
    "getTankmanType", 
    "setRoles", 
    "setSlotIdx", 
    "tankman"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_widget_slot_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel.getRoles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_widget_slot_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel.getRolesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_widget_slot_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel.getSlotIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_widget_slot_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel.getTankmanType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_widget_slot_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel.setRoles

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_widget_slot_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel.setSlotIdx

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_widget_slot_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel.tankman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel"
}

### gui.impl.lobby.crew.widget.crew_widget.DOG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.crew.widget.crew_widget.EmptySkillTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "_skillIndex", 
    "_tankman", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.crew.widget.crew_widget.EmptySkillTooltip._onLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.EmptySkillTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/tooltips/empty_skill_tooltip.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.EmptySkillTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.EmptySkillTooltip"
}

### gui.impl.lobby.crew.widget.crew_widget.GUI_ITEM_TYPE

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

### gui.impl.lobby.crew.widget.crew_widget.Generator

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
    "typing.Iterator"
  ]
}

### gui.impl.lobby.crew.widget.crew_widget.IAppLoader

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

### gui.impl.lobby.crew.widget.crew_widget.IAppLoader.attachCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IAppLoader", 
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

### gui.impl.lobby.crew.widget.crew_widget.IAppLoader.changeSpace

- Kind: method
- Signature: (self, space)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IAppLoader", 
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

### gui.impl.lobby.crew.widget.crew_widget.IAppLoader.createBattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IAppLoader", 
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

### gui.impl.lobby.crew.widget.crew_widget.IAppLoader.createLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IAppLoader", 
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

### gui.impl.lobby.crew.widget.crew_widget.IAppLoader.destroyBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IAppLoader", 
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

### gui.impl.lobby.crew.widget.crew_widget.IAppLoader.destroyLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IAppLoader", 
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

### gui.impl.lobby.crew.widget.crew_widget.IAppLoader.detachCursor

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IAppLoader", 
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

### gui.impl.lobby.crew.widget.crew_widget.IAppLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IAppLoader", 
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

### gui.impl.lobby.crew.widget.crew_widget.IAppLoader.getApp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IAppLoader", 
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

### gui.impl.lobby.crew.widget.crew_widget.IAppLoader.getAppStateID

- Kind: method
- Signature: (self, appNS)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IAppLoader", 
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

### gui.impl.lobby.crew.widget.crew_widget.IAppLoader.getDefBattleApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IAppLoader", 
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

### gui.impl.lobby.crew.widget.crew_widget.IAppLoader.getDefLobbyApp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IAppLoader", 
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

### gui.impl.lobby.crew.widget.crew_widget.IAppLoader.getSpaceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IAppLoader", 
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

### gui.impl.lobby.crew.widget.crew_widget.IAppLoader.getWaitingWorker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IAppLoader", 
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

### gui.impl.lobby.crew.widget.crew_widget.IAppLoader.handleKey

- Kind: method
- Signature: (self, appNS, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IAppLoader", 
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

### gui.impl.lobby.crew.widget.crew_widget.IAppLoader.init

- Kind: method
- Signature: (self, appFactory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IAppLoader", 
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

### gui.impl.lobby.crew.widget.crew_widget.IAppLoader.showLobby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IAppLoader", 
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

### gui.impl.lobby.crew.widget.crew_widget.IAppLoader.switchAccountEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IAppLoader", 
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

### gui.impl.lobby.crew.widget.crew_widget.IAppLoader.syncCursor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IAppLoader", 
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

### gui.impl.lobby.crew.widget.crew_widget.IGlobalListener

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

### gui.impl.lobby.crew.widget.crew_widget.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IGlobalListener", 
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

### gui.impl.lobby.crew.widget.crew_widget.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IGlobalListener", 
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

### gui.impl.lobby.crew.widget.crew_widget.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IGlobalListener", 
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

### gui.impl.lobby.crew.widget.crew_widget.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IGlobalListener", 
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

### gui.impl.lobby.crew.widget.crew_widget.IItemsCache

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

### gui.impl.lobby.crew.widget.crew_widget.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IItemsCache"
}

### gui.impl.lobby.crew.widget.crew_widget.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IItemsCache", 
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

### gui.impl.lobby.crew.widget.crew_widget.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IItemsCache", 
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

### gui.impl.lobby.crew.widget.crew_widget.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IItemsCache"
}

### gui.impl.lobby.crew.widget.crew_widget.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IItemsCache", 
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

### gui.impl.lobby.crew.widget.crew_widget.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IItemsCache", 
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

### gui.impl.lobby.crew.widget.crew_widget.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IItemsCache"
}

### gui.impl.lobby.crew.widget.crew_widget.IWotPlusController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "activateProBoostOnVehicle", 
    "activateWotPlusDev", 
    "canBeProBoosted", 
    "getActiveSubscriptionPlatform", 
    "getBillingPeriod", 
    "getCrewAssistOrderSets", 
    "getExclusiveVehicles", 
    "getExpiryTime", 
    "getFormattedDailyAttendanceBonuses", 
    "getGoldReserve", 
    "getMostPopularOptDevicesLoadout", 
    "getNextBillingTime", 
    "getOptDeviceAssistPresets", 
    "getProBoostActivationTime", 
    "getProBoostedVehicleInvID", 
    "getSRCAssetManager", 
    "getServiceRecordBackgroundID", 
    "getServiceRecordRibbonID", 
    "getSettingsStorage", 
    "getStartTime", 
    "getState", 
    "getTier", 
    "getVehicleIDWithIdleXP", 
    "hasCrewAssistOrderSets", 
    "hasOptDeviceAssistLoadout", 
    "hasSteamSubscription", 
    "hasSubscription", 
    "hasVehicleCrewIdleXP", 
    "isCrewAssistEnabled", 
    "isDailyAttendanceQuest", 
    "isFreeToDemount", 
    "isSubscriptionBoughtViaPlatform", 
    "isWotPlusVisible", 
    "onAttendanceUpdated", 
    "onDailyAttendanceUpdate", 
    "onDataChanged", 
    "onEnabledStatusChanged", 
    "onPendingRentChanged", 
    "onProBoostCooldownIsFinished", 
    "processSwitchNotifications", 
    "selectIdleCrewXPVehicle", 
    "simulateNewGameDay", 
    "simulateWGMoneyBalanceUpdate", 
    "toggleWotPlusDev", 
    "validateCrewAssistOrderSets"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.activateProBoostOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IWotPlusController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleInvID", 
      "successCallback", 
      "errorCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.activateWotPlusDev

- Kind: method
- Signature: (self, expirySecondsInFuture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "expirySecondsInFuture"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.canBeProBoosted

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getActiveSubscriptionPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getBillingPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IWotPlusController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "tankmanRole"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getFormattedDailyAttendanceBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getMostPopularOptDevicesLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getNextBillingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getOptDeviceAssistPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getProBoostActivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getProBoostedVehicleInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getSRCAssetManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getServiceRecordBackgroundID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getServiceRecordRibbonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getVehicleIDWithIdleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.hasCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IWotPlusController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "tankmanRole"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.hasOptDeviceAssistLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.hasSteamSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.hasSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.hasVehicleCrewIdleXP

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.isCrewAssistEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.isDailyAttendanceQuest

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.isFreeToDemount

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "device"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.isSubscriptionBoughtViaPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.isWotPlusVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.onDailyAttendanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.selectIdleCrewXPVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IWotPlusController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleInvID", 
      "successCallback", 
      "errorCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.simulateNewGameDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.simulateWGMoneyBalanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.toggleWotPlusDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.validateCrewAssistOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "orderSets"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.IdleCrewBonusEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ACTIVEONANOTHERVEHICLE", 
    "ACTIVEONCURRENTVEHICLE", 
    "DISABLED", 
    "ENABLED", 
    "INCOMPATIBLEWITHCURRENTVEHICLE", 
    "INVISIBLE", 
    "POSTPROGRESSIONREACHED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.crew.widget.crew_widget.MAX_SKILL_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.widget.crew_widget.NO_SLOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.widget.crew_widget.NO_TANKMAN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.widget.crew_widget.NO_VEHICLE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.widget.crew_widget.NamedTuple

- Kind: function
- Signature: (typename, fields)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "typename", 
      "fields"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 2237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.OrderedDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

### gui.impl.lobby.crew.widget.crew_widget.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16467, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "iterable", 
      "value"
    ], 
    "code_flags": 16467, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 322, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16499, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 278, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.object>"
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.OrderedDict", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "last"
    ], 
    "code_flags": 16467, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.OrderedDict", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.OrderedDict", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.widget.crew_widget.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.OrderedDict", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/Lib/_abcoll.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.PyResAccessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "dyn", 
    "exists", 
    "isValid", 
    "items", 
    "keys", 
    "length", 
    "num", 
    "values"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### gui.impl.lobby.crew.widget.crew_widget.PyResAccessor.dyn

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dyn(*args, **kwargs)
Overloaded function.

1. dyn(self: _wulf.ResAccessor, attr: unicode) -> _wulf.ResAccessor

Return the child node named `attr` (str) or indexed `attr` (int),
without raising if it doesn't exist - check the result's validity
(bool(node)) before using it.

2. dyn(self: _wulf.ResAccessor, attr: object, default: object = None) -> object

Return the child node named/indexed `attr`, or `default` (or the
'invalid' node if `default` is None) when no such child exists.


Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.PyResAccessor", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dyn(*args, **kwargs)\nOverloaded function.\n\n1. dyn(self: _wulf.ResAccessor, attr: unicode) -> _wulf.ResAccessor\n\nReturn the child node named `attr` (str) or indexed `attr` (int),\nwithout raising if it doesn't exist - check the result's validity\n(bool(node)) before using it.\n\n2. dyn(self: _wulf.ResAccessor, attr: object, default: object = None) -> object\n\nReturn the child node named/indexed `attr`, or `default` (or the\n'invalid' node if `default` is None) when no such child exists.\n", 
    "kind": "native_callable"
  }
}

### gui.impl.lobby.crew.widget.crew_widget.PyResAccessor.exists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

exists(self: _wulf.ResAccessor) -> bool

Return True if this node has an actual resource attached (not just a folder).


Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.PyResAccessor", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "exists(self: _wulf.ResAccessor) -> bool\n\nReturn True if this node has an actual resource attached (not just a folder).\n", 
    "kind": "native_callable"
  }
}

### gui.impl.lobby.crew.widget.crew_widget.PyResAccessor.isValid

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isValid(self: _wulf.ResAccessor) -> bool

Return True if this node is a valid, currently available resource (same as bool()).


Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.PyResAccessor", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isValid(self: _wulf.ResAccessor) -> bool\n\nReturn True if this node is a valid, currently available resource (same as bool()).\n", 
    "kind": "native_callable"
  }
}

### gui.impl.lobby.crew.widget.crew_widget.PyResAccessor.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

items(self: _wulf.ResAccessor) -> list

Return a list of (name, ResAccessor) tuples for every currently
available direct child.


Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.PyResAccessor", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "items(self: _wulf.ResAccessor) -> list\n\nReturn a list of (name, ResAccessor) tuples for every currently\navailable direct child.\n", 
    "kind": "native_callable"
  }
}

### gui.impl.lobby.crew.widget.crew_widget.PyResAccessor.keys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

keys(self: _wulf.ResAccessor) -> list

Return the list of this node's direct child names.


Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.PyResAccessor", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "keys(self: _wulf.ResAccessor) -> list\n\nReturn the list of this node's direct child names.\n", 
    "kind": "native_callable"
  }
}

### gui.impl.lobby.crew.widget.crew_widget.PyResAccessor.length

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

length(self: _wulf.ResAccessor) -> int

Return the number of direct children of this node (same as len()).


Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.PyResAccessor", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "length(self: _wulf.ResAccessor) -> int\n\nReturn the number of direct children of this node (same as len()).\n", 
    "kind": "native_callable"
  }
}

### gui.impl.lobby.crew.widget.crew_widget.PyResAccessor.num

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

num(*args, **kwargs)
Overloaded function.

1. num(self: _wulf.ResAccessor, attr: unicode) -> _wulf.ResAccessor

Alias for dyn(attr) - access a child whose name is a digit-prefixed
(e.g. numeric) key.

2. num(self: _wulf.ResAccessor, attr: object, default: object = None) -> object

Alias for dyn(attr, default) - access a child whose name is a
digit-prefixed (e.g. numeric) key, with a fallback default.


Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.PyResAccessor", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "num(*args, **kwargs)\nOverloaded function.\n\n1. num(self: _wulf.ResAccessor, attr: unicode) -> _wulf.ResAccessor\n\nAlias for dyn(attr) - access a child whose name is a digit-prefixed\n(e.g. numeric) key.\n\n2. num(self: _wulf.ResAccessor, attr: object, default: object = None) -> object\n\nAlias for dyn(attr, default) - access a child whose name is a\ndigit-prefixed (e.g. numeric) key, with a fallback default.\n", 
    "kind": "native_callable"
  }
}

### gui.impl.lobby.crew.widget.crew_widget.PyResAccessor.values

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

values(self: _wulf.ResAccessor) -> list

Return a list of ResAccessor for every currently available direct child.


Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.PyResAccessor", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "values(self: _wulf.ResAccessor) -> list\n\nReturn a list of ResAccessor for every currently available direct child.\n", 
    "kind": "native_callable"
  }
}

### gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_QuickTrainingCrewWidget__updatePossibleSkillsEfficiency", 
    "_QuickTrainingCrewWidget__updatePossibleSkillsViewModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_cachePossibleSkillsEfficiency", 
    "_cachePossibleSkillsLevels", 
    "_finalize", 
    "_getLastSkillLevelFormat", 
    "_getTankmanSkillProgress", 
    "_onSlotClick", 
    "_updateButtonsBar", 
    "clearPossibleSkillsLevelCache", 
    "updatePossibleSkillsLevel", 
    "updateVmSlotsData"
  ], 
  "bases": [
    "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
  ]
}

### gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget._QuickTrainingCrewWidget__updatePossibleSkillsEfficiency

- Kind: method
- Signature: (self, vmSlots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vmSlots"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget._QuickTrainingCrewWidget__updatePossibleSkillsViewModel

- Kind: method
- Signature: (self, vmSlots)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vmSlots"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 732, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget._getLastSkillLevelFormat

- Kind: method
- Signature: (self, lastSkillLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lastSkillLevel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget._getTankmanSkillProgress

- Kind: method
- Signature: (self, tman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tman"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 748, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget._onSlotClick

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 741, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget._updateButtonsBar

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vmButtonsBar", 
      "isCrewEmpty"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 737, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget.clearPossibleSkillsLevelCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget.updatePossibleSkillsLevel

- Kind: method
- Signature: (self, possibleSkillsLevels, skillsEffLevels)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "possibleSkillsLevels", 
      "skillsEffLevels"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 723, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget.updateVmSlotsData

- Kind: method
- Signature: (self, vmSlotsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vmSlotsList"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.SKILL_EFFICIENCY_UNTRAINED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "MAX_FRACTION", 
    "MIN_FRACTION", 
    "NDIG", 
    "_SkillLvlFormatter__lvlCost", 
    "_SkillLvlFormatter__residual", 
    "_SkillLvlFormatter__skillLvl", 
    "_cmp", 
    "formatLvl", 
    "formattedSkillLvl", 
    "intSkillLvl", 
    "isSkillLvl", 
    "lvlCostXp", 
    "makeRealLvl", 
    "realSkillLvl", 
    "residualXp", 
    "roundLvl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter._cmp

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/skill_formatters.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter.formatLvl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/skill_formatters.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter.formattedSkillLvl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter"
}

### gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter.intSkillLvl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter"
}

### gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter.isSkillLvl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter"
}

### gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter.lvlCostXp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter"
}

### gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter.makeRealLvl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/skill_formatters.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter.realSkillLvl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter"
}

### gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter.residualXp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter"
}

### gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter.roundLvl

- Kind: method
- Signature: (realNumber, ndig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "realNumber", 
      "ndig"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/skill_formatters.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.SkillsTrainingCrewWidget

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillTankmanModel", 
    "updateSelectedSkills"
  ], 
  "bases": [
    "gui.impl.lobby.crew.widget.crew_widget.CrewWidget"
  ]
}

### gui.impl.lobby.crew.widget.crew_widget.SkillsTrainingCrewWidget._fillTankmanModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.SkillsTrainingCrewWidget", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vmTankman", 
      "tman", 
      "isLessMastered"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 831, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.SkillsTrainingCrewWidget.updateSelectedSkills

- Kind: method
- Signature: (self, tankman, selectedSkills, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.SkillsTrainingCrewWidget", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "tankman", 
      "selectedSkills", 
      "role"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/widget/crew_widget.py", 
    "first_line": 807, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.SlotSizeMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "COMPACT", 
    "DEFAULT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.lobby.crew.widget.crew_widget.TOOLTIPS_CONSTANTS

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

### gui.impl.lobby.crew.widget.crew_widget.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 128, 
  "attribute_names": [
    "NO_VEHICLE_INV_ID", 
    "ROLES", 
    "TANKMEN_ROLES_ORDER", 
    "_NON_COMMANDER_SKILLS", 
    "_Tankman__brotherhoodMarkedAsActive", 
    "_Tankman__descriptor", 
    "_Tankman__packSkill", 
    "_bonusSkills", 
    "_buildSkills", 
    "_buildSkillsMap", 
    "_combinedRoles", 
    "_comparator", 
    "_compare", 
    "_dismissedAt", 
    "_equippedSkinID", 
    "_invID", 
    "_isDismissed", 
    "_itemTypeID", 
    "_itemTypeName", 
    "_itemsCache", 
    "_nationID", 
    "_skills", 
    "_skillsMap", 
    "_skinID", 
    "_vehicleBonuses", 
    "_vehicleDescr", 
    "_vehicleInvID", 
    "_vehicleNativeDescr", 
    "_vehicleSlotIdx", 
    "allSkillsLearned", 
    "availableSkills", 
    "bigIconDynAccessorWithSkin", 
    "bonusRoles", 
    "bonusSkills", 
    "bonusSkillsCount", 
    "bonusSkillsCountByRole", 
    "bonusSkillsLevels", 
    "bonusSlotsLevels", 
    "brotherhoodIsActive", 
    "buildBonusSkills", 
    "canHaveBoosterBonus", 
    "canLearnSkills", 
    "canUseSkillsInCurrentVehicle", 
    "combinedRoles", 
    "crewLevelIncrease", 
    "currentVehicleSkillsEfficiency", 
    "descriptor", 
    "dismissedAt", 
    "earnedSkills", 
    "earnedSkillsCount", 
    "efficiencyRoleLevel", 
    "extensionLessIcon", 
    "extensionLessIconRank", 
    "firstUserName", 
    "freeSkills", 
    "freeSkillsCount", 
    "freeSkillsNames", 
    "fullUserName", 
    "getDescription", 
    "getExtensionLessIconWithSkin", 
    "getFullUserNameWithSkin", 
    "getKpi", 
    "getNextLevelXpCost", 
    "getNextSkillXpCost", 
    "getPossibleSkills", 
    "getPossibleSkillsByRole", 
    "getVehicle", 
    "hasLowEfficiencyOnCurrentVehicle", 
    "hasNewSkill", 
    "hasSkillToLearn", 
    "icon", 
    "iconRank", 
    "invID", 
    "isDismissed", 
    "isFemale", 
    "isInNativeTank", 
    "isInPremiumTank", 
    "isInSkin", 
    "isInTank", 
    "isLockedByVehicle", 
    "isMaxCurrentVehicleSkillsEfficiency", 
    "isMaxRoleEfficiency", 
    "isMaxRoleLevel", 
    "isMaxSkillEfficiency", 
    "isRestorable", 
    "isSearchableByName", 
    "isSearchableBySkinName", 
    "isUntrained", 
    "itemTypeID", 
    "itemTypeName", 
    "lastUserName", 
    "loreDescription", 
    "maxSkillsCount", 
    "nationID", 
    "nativeTankRealRoleLevel", 
    "newBonusSkillsCountByRole", 
    "newFreeSkillsCount", 
    "newSkillsCount", 
    "rankUserName", 
    "realRoleLevel", 
    "rebuildSkills", 
    "role", 
    "roleLevel", 
    "roleUserName", 
    "roles", 
    "rolesInNativeVehicle", 
    "selectedFreeSkillsCount", 
    "setBrotherhoodActivity", 
    "setCombinedRoles", 
    "skillAlreadyLearned", 
    "skillIsInProgress", 
    "skillRoles", 
    "skills", 
    "skillsCount", 
    "skillsEfficiency", 
    "skillsEfficiencyXP", 
    "skillsInProgress", 
    "skillsLevels", 
    "skillsMap", 
    "skin", 
    "skinID", 
    "updateBonusesFromVehicle", 
    "vehicleBonuses", 
    "vehicleDescr", 
    "vehicleInvID", 
    "vehicleNativeDescr", 
    "vehicleNativeType", 
    "vehicleSlotIdx"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.GUIItem"
  ]
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman._Tankman__packSkill

- Kind: method
- Signature: (self, skillItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillItem"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 935, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman._buildSkills

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman._buildSkillsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 932, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman._equippedSkinID

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.allSkillsLearned

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 819, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.availableSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "useCombinedRoles"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 639, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.bigIconDynAccessorWithSkin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.bonusRoles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 890, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.bonusSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.bonusSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.bonusSkillsCountByRole

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.bonusSkillsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.bonusSlotsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.brotherhoodIsActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 906, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.buildBonusSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "proxy", 
      "bonusSkillsLevels", 
      "bonusRoles"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.canHaveBoosterBonus

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.canLearnSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.canUseSkillsInCurrentVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.combinedRoles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.crewLevelIncrease

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.currentVehicleSkillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.descriptor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.dismissedAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.earnedSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.earnedSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.efficiencyRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.extensionLessIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.extensionLessIconRank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.firstUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.freeSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.freeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.freeSkillsNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.fullUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.getExtensionLessIconWithSkin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 769, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.getFullUserNameWithSkin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 779, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.getKpi

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.getNextLevelXpCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.getNextSkillXpCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 723, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.getPossibleSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.getPossibleSkillsByRole

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "target"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "<default:gui.shared.gui_items.Tankman.Target>"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 842, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.hasLowEfficiencyOnCurrentVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.hasNewSkill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "useCombinedRoles"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.hasSkillToLearn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 876, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.iconRank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.isDismissed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.isFemale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.isInNativeTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.isInPremiumTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.isInSkin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.isInTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.isLockedByVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.isMaxCurrentVehicleSkillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.isMaxRoleEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.isMaxRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.isMaxSkillEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.isRestorable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.isSearchableByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.isSearchableBySkinName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 787, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.isUntrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.itemTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.lastUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.loreDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.maxSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.nationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.nativeTankRealRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.newBonusSkillsCountByRole

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.newFreeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.newSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.rankUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.realRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.rebuildSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 918, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.roleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.roleUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.roles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 881, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.rolesInNativeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 893, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.selectedFreeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.setBrotherhoodActivity

- Kind: method
- Signature: (self, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "active"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 909, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.setCombinedRoles

- Kind: method
- Signature: (self, combinedRoles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "combinedRoles"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 915, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.skillAlreadyLearned

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 809, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.skillIsInProgress

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 812, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.skillRoles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.skills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.skillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.skillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.skillsEfficiencyXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.skillsInProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.skillsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.skillsMap

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.skin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.skinID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.updateBonusesFromVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.vehicleBonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.vehicleDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.vehicleInvID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.vehicleNativeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.vehicleNativeType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.Tankman.vehicleSlotIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.Tankman"
}

### gui.impl.lobby.crew.widget.crew_widget.ToggleState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DISABLED", 
    "HIDDEN", 
    "OFF", 
    "ON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.crew.widget.crew_widget.TooltipConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "ACHIEVEMENT", 
    "COMMANDER_BONUS", 
    "CREW_SKILL_UNTRAINED", 
    "DIRECTIVE", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_FULLY_TRAINED", 
    "SKILL", 
    "SKILLS_EFFICIENCY", 
    "SKILL_ALT", 
    "SKIN", 
    "TANKMAN", 
    "TANKMAN_NOT_RECRUITED", 
    "UNIQUE_VOICEOVER_WITCHES", 
    "VEHICLE_CREW_MEMBER_IN_HANGAR", 
    "VEHICLE_PREVIEW_CREW_MEMBER", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crew.widget.crew_widget.TooltipConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.TooltipConstants", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/tooltip_constants.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.VEHICLE_TAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "CANNOT_BE_SOLD", 
    "CLAN_WARS_BATTLES", 
    "COMP7_BATTLES", 
    "CREW_HIDDEN", 
    "CREW_LOCKED", 
    "DISABLED_IN_ROAMING", 
    "EARN_CRYSTALS", 
    "EPIC_BATTLES", 
    "EQUIPMENT_LOCKED", 
    "EVENT", 
    "EXCLUDED_FROM_SANDBOX", 
    "FREE_XP_RESERVE", 
    "FUN_RANDOM", 
    "MAPS_TRAINING", 
    "MODE_HIDDEN", 
    "NO_CREW_TRANSFER_PENALTY_TAG", 
    "OBSERVER", 
    "OPTIONAL_DEVICES_LOCKED", 
    "OUTFIT_LOCKED", 
    "PREMIUM", 
    "PREMIUM_IGR", 
    "PROGRESSION_DECALS_ONLY", 
    "RENT_PROMOTION", 
    "SECRET", 
    "SPECIAL", 
    "STORAGE_HIDDEN", 
    "T34_DISCLAIMER", 
    "TELECOM", 
    "UNRECOVERABLE", 
    "WOT_PLUS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.crew.widget.crew_widget.VIEW_ALIAS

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

### gui.impl.lobby.crew.widget.crew_widget.VehicleTmenXPAccelerator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_errorHandler", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.vehicle.VehicleSettingsProcessor"
  ]
}

### gui.impl.lobby.crew.widget.crew_widget.VehicleTmenXPAccelerator._errorHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.VehicleTmenXPAccelerator", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "code", 
      "errStr", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 1055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.VehicleTmenXPAccelerator._successHandler

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.VehicleTmenXPAccelerator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "code", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/processors/vehicle.py", 
    "first_line": 1062, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.ViewFlags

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

### gui.impl.lobby.crew.widget.crew_widget.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.ViewFlags", 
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

### gui.impl.lobby.crew.widget.crew_widget.ViewImpl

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

### gui.impl.lobby.crew.widget.crew_widget.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.ViewImpl", 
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

### gui.impl.lobby.crew.widget.crew_widget.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.ViewImpl", 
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

### gui.impl.lobby.crew.widget.crew_widget.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.ViewImpl", 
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

### gui.impl.lobby.crew.widget.crew_widget.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.ViewImpl", 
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

### gui.impl.lobby.crew.widget.crew_widget.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.ViewImpl", 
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

### gui.impl.lobby.crew.widget.crew_widget.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.ViewImpl", 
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

### gui.impl.lobby.crew.widget.crew_widget.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.ViewImpl", 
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

### gui.impl.lobby.crew.widget.crew_widget.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.ViewImpl", 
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

### gui.impl.lobby.crew.widget.crew_widget.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.ViewImpl", 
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

### gui.impl.lobby.crew.widget.crew_widget.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.ViewImpl", 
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

### gui.impl.lobby.crew.widget.crew_widget.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.ViewImpl", 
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

### gui.impl.lobby.crew.widget.crew_widget.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.ViewImpl", 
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

### gui.impl.lobby.crew.widget.crew_widget.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.ViewImpl", 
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

### gui.impl.lobby.crew.widget.crew_widget.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.ViewImpl", 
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

### gui.impl.lobby.crew.widget.crew_widget.ViewSettings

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

### gui.impl.lobby.crew.widget.crew_widget.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.ViewSettings", 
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

### gui.impl.lobby.crew.widget.crew_widget.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.ViewSettings"
}

### gui.impl.lobby.crew.widget.crew_widget.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.ViewSettings"
}

### gui.impl.lobby.crew.widget.crew_widget.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.ViewSettings"
}

### gui.impl.lobby.crew.widget.crew_widget.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.ViewSettings"
}

### gui.impl.lobby.crew.widget.crew_widget.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.widget.crew_widget.ViewSettings"
}

### gui.impl.lobby.crew.widget.crew_widget.chain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.widget.crew_widget.checkForTags

- Kind: function
- Signature: (vTags, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vTags", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/__init__.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.createBackportTooltipContent

- Kind: function
- Signature: (specialAlias=, specialArgs=, isSpecial=True, tooltip=, tooltipData=, isWulfTooltip=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "specialAlias", 
      "specialArgs", 
      "isSpecial", 
      "tooltip", 
      "tooltipData", 
      "isWulfTooltip"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "True", 
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/backport/backport_tooltip.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.createContextMenuData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "contextMenuType", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/backport/backport_context_menu.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.createPopOverData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "alias", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/backport/backport_pop_over.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.crewBooksViewedCache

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
    "filename": "scripts/client/gui/impl/auxiliary/crew_books_helper.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.descriptor

- Kind: function
- Signature: (class_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "class_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.g_clientUpdateManager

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

### gui.impl.lobby.crew.widget.crew_widget.g_playerEvents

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

### gui.impl.lobby.crew.widget.crew_widget.getIconResourceName

- Kind: function
- Signature: (vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 3008, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.getLessMasteredIDX

- Kind: function
- Signature: (tankmenDescrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tankmenDescrs"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 2720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.getLowEfficiencyCrew

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 3204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.getSkillsLevelsForXp

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "tankman", 
      "possibleXp"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/skill_helpers.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.getTankmanSkill

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "skillName", 
      "skillRole", 
      "tankman", 
      "proxy", 
      "customCrewName", 
      "level", 
      "tankmanRole"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/tankman_skill.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.widget.crew_widget.getTmanNewSkillCount

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "tankman", 
      "useOnlyFull", 
      "withFree"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/skill_helpers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.int2roman

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "number"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.isTagsSetOk

- Kind: function
- Signature: (tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/passive_xp.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.renewableSubscriptionsConfigSchema

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "renewable_subscription_common.schema._SubscriptionFeaturesSchema"
}

### gui.impl.lobby.crew.widget.crew_widget.setTmanBonusSkillsModel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "listVM", 
      "tman", 
      "bonusSlotsLevels", 
      "selectedRole", 
      "selectedSkills"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/model_setters.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.setTmanMajorSkillsModel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "listVM", 
      "tman", 
      "useOnlyFull", 
      "possibleSkillsLevels", 
      "customCrewName", 
      "isRecruit"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False", 
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/model_setters.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.setTmanSkillsModel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "sm", 
      "tman", 
      "useOnlyFull", 
      "possibleSkillsLevels", 
      "fillBonusSkills", 
      "isRecruit", 
      "compVeh", 
      "customCrewName"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False", 
      "", 
      "True", 
      "False", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/model_setters.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.sortTankmanRoles

- Kind: function
- Signature: (roles, rolesOrder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "roles", 
      "rolesOrder"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.widget.crew_widget.wg_async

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

### gui.impl.lobby.crew.widget.crew_widget.wg_await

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

- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings._getValue (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings._readSection (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings._readUserSection (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings._setValue (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings.clearCache (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings.convert (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getCounters (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getFavorites (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getFilter (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getManualData (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getNotifications (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getSettings (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings.rebindKey (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings.setCounters (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings.setFavorites (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings.setFilter (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings.setManualData (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings.setNotifications (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings.setSettings (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.BackportContextMenuWindow — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.BackportContextMenuWindow._BackportContextMenuWindow__contextMenuHideHandler (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.BackportContextMenuWindow — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.BackportContextMenuWindow._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.BackportContextMenuWindow — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.BackportContextMenuWindow._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.BackportContextMenuWindow — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.BackportPopOverContent — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.BackportPopOverContent._BackportPopOverContent__onPopOverDestroy (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.BackportPopOverContent — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.BackportPopOverContent._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.BackportPopOverContent — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.BackportPopOverContent._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.BackportPopOverContent — INHERITS → gui.impl.pub.view_impl.PopOverViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.BuildedMessage — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.BuildedMessage._asdict (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.BuildedMessage — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.BuildedMessage._make (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.BuildedMessage — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.BuildedMessage._replace (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.BuildedMessage — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.BuildedMessage.iconFrom (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.BuildedMessage — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.BuildedMessage.iconTo (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.BuildedMessage — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.BuildedMessage.text (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.BuildedMessage — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.BuildedMessage.vehFromCD (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.BuildedMessage — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.BuildedMessage.vehToCD (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.BuildedMessage — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.ButtonType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.CACHE_SYNC_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.CONTEXT_MENU_HANDLER_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.CrewConstants — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.CrewHeaderTooltipView — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewHeaderTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewHeaderTooltipView — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.CrewHeaderTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.CrewHeaderTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getButtonsBarType (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getCurrentLayoutID (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getHasDog (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getIsCrewLocked (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getNation (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getPreviousLayoutID (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getSelectedSlotIdx (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getSlotSizeMode (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getSlots (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getSlotsType (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getVehicleName (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.getVehicleType (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.setCurrentLayoutID (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.setHasDog (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.setIsCrewLocked (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.setIsDisabled (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.setNation (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.setPreviousLayoutID (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.setSelectedSlotIdx (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.setSlotSizeMode (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.setSlots (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.setVehicleName (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.setVehicleType (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel.buttonsBar (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel.getRoles (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel.getRolesType (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel.getSlotIdx (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel.getTankmanType (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel.setRoles (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel.setSlotIdx (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel.tankman (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidgetSlotModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__buildConfirmationMessage (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__checkDog (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__checkIsTankmanUpdated (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__fillSlotsList (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__fillVehicleInfo (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__findTmanData (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__getIdleCrewState (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__getSlotIdxByTankmanID (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__idleCrewXPUpdated (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__onAccelerateCrewTrainingConfirmed (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__onAcceleratedTrainingClick (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__onAccountSettingsChanging (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__onCacheResync (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__onChangeCrewClick (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__onCrewBooksClick (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__onDogMoreInfoClick (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__onVehicleDossierUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__onWotPlusClick (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__setSlotMode (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__updateCrewBooksAmount (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__updateCrewBooksDiscount (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__updateTankmen (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__updateWidgetModel (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__updateWidgetModelByTankman (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__updateWidgetModelByVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget._CrewWidget__updateWotPlusButtonModel (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget._fillTankmanModel (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget._getContextMenuType (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget._getEvents (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget._getLastSkillLevelFormat (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget._getTankmanSkillProgress (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget._onConfigModelUpdated (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget._onSlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget._updateButtonsBar (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget.getSlotIdxByTankmanID (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget.getWidgetData (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget.setCurrentViewID (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget.updateDisableState (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget.updateSlotIdx (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget.updateTankmanId (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget.updateVehicleInvID (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.CrewWidget.updateVmSlotsData (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.CrewWidget.currentViewID (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.CrewWidget.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.CrewWidget — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.EmptySkillTooltip — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.EmptySkillTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.EmptySkillTooltip — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.EmptySkillTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.EmptySkillTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.Generator — INHERITS → typing.Iterator (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IAppLoader.fini (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IAppLoader.init (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IAppLoader — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IAppLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getState (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getTier (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.IWotPlusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.IdleCrewBonusEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.OrderedDict — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.OrderedDict.clear (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.OrderedDict — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.OrderedDict.copy (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.OrderedDict — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.OrderedDict.fromkeys (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.OrderedDict — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.OrderedDict.items (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.OrderedDict — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.OrderedDict.iteritems (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.OrderedDict — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.OrderedDict.iterkeys (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.OrderedDict — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.OrderedDict.itervalues (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.OrderedDict — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.OrderedDict.keys (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.OrderedDict — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.OrderedDict.move_to_end (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.OrderedDict — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.OrderedDict.pop (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.OrderedDict — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.OrderedDict.popitem (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.OrderedDict — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.OrderedDict.setdefault (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.OrderedDict — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.OrderedDict.update (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.OrderedDict — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.OrderedDict.values (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.PyResAccessor — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.PyResAccessor.dyn (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.PyResAccessor — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.PyResAccessor.exists (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.PyResAccessor — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.PyResAccessor.isValid (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.PyResAccessor — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.PyResAccessor.items (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.PyResAccessor — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.PyResAccessor.keys (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.PyResAccessor — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.PyResAccessor.length (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.PyResAccessor — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.PyResAccessor.num (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.PyResAccessor — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.PyResAccessor.values (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.PyResAccessor — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget._QuickTrainingCrewWidget__updatePossibleSkillsEfficiency (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget._QuickTrainingCrewWidget__updatePossibleSkillsViewModel (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget._getLastSkillLevelFormat (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget._getTankmanSkillProgress (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget._onSlotClick (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget._updateButtonsBar (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget.clearPossibleSkillsLevelCache (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget.updatePossibleSkillsLevel (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget.updateVmSlotsData (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.QuickTrainingCrewWidget — INHERITS → gui.impl.lobby.crew.widget.crew_widget.CrewWidget (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter._cmp (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter.formatLvl (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter.makeRealLvl (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter.roundLvl (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter.formattedSkillLvl (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter.intSkillLvl (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter.isSkillLvl (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter.lvlCostXp (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter.realSkillLvl (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter.residualXp (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.SkillLvlFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.SkillsTrainingCrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.SkillsTrainingCrewWidget._fillTankmanModel (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.SkillsTrainingCrewWidget — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.SkillsTrainingCrewWidget.updateSelectedSkills (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.SkillsTrainingCrewWidget — INHERITS → gui.impl.lobby.crew.widget.crew_widget.CrewWidget (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.SlotSizeMode — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.Tankman._Tankman__packSkill (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.Tankman._buildSkills (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.Tankman._buildSkillsMap (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.Tankman._compare (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.Tankman._equippedSkinID (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.Tankman.allSkillsLearned (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.Tankman.availableSkills (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.Tankman.bonusRoles (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.Tankman.brotherhoodIsActive (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.Tankman.buildBonusSkills (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.Tankman.canHaveBoosterBonus (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.Tankman.canLearnSkills (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.Tankman.getDescription (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.Tankman.getExtensionLessIconWithSkin (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.Tankman.getFullUserNameWithSkin (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.Tankman.getKpi (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.Tankman.getNextLevelXpCost (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.Tankman.getNextSkillXpCost (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.Tankman.getPossibleSkills (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.Tankman.getPossibleSkillsByRole (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.Tankman.getVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.Tankman.hasNewSkill (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.Tankman.hasSkillToLearn (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.Tankman.isLockedByVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.Tankman.isRestorable (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.Tankman.isSearchableByName (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.Tankman.isSearchableBySkinName (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.Tankman.rebuildSkills (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.Tankman.roles (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.Tankman.rolesInNativeVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.Tankman.setBrotherhoodActivity (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.Tankman.setCombinedRoles (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.Tankman.skillAlreadyLearned (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.Tankman.skillIsInProgress (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.Tankman.updateBonusesFromVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.bigIconDynAccessorWithSkin (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.bonusSkills (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.bonusSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.bonusSkillsCountByRole (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.bonusSkillsLevels (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.bonusSlotsLevels (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.canUseSkillsInCurrentVehicle (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.combinedRoles (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.crewLevelIncrease (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.currentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.descriptor (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.dismissedAt (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.earnedSkills (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.earnedSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.efficiencyRoleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.extensionLessIcon (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.extensionLessIconRank (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.firstUserName (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.freeSkills (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.freeSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.freeSkillsNames (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.fullUserName (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.hasLowEfficiencyOnCurrentVehicle (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.icon (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.iconRank (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.invID (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.isDismissed (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.isFemale (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.isInNativeTank (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.isInPremiumTank (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.isInSkin (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.isInTank (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.isMaxCurrentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.isMaxRoleEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.isMaxRoleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.isMaxSkillEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.isUntrained (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.itemTypeID (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.itemTypeName (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.lastUserName (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.loreDescription (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.maxSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.nationID (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.nativeTankRealRoleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.newBonusSkillsCountByRole (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.newFreeSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.newSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.rankUserName (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.realRoleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.role (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.roleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.roleUserName (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.selectedFreeSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.skillRoles (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.skills (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.skillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.skillsEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.skillsEfficiencyXP (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.skillsInProgress (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.skillsLevels (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.skillsMap (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.skin (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.skinID (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.vehicleBonuses (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.vehicleDescr (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.vehicleInvID (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.vehicleNativeDescr (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.vehicleNativeType (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.Tankman.vehicleSlotIdx (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.Tankman — INHERITS → gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.ToggleState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.TooltipConstants — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.TooltipConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.TooltipConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.VEHICLE_TAGS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.VehicleTmenXPAccelerator — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.VehicleTmenXPAccelerator._errorHandler (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.VehicleTmenXPAccelerator — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.VehicleTmenXPAccelerator._successHandler (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.VehicleTmenXPAccelerator — INHERITS → gui.shared.gui_items.processors.vehicle.VehicleSettingsProcessor (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.ViewFlags — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.ViewSettings — DECLARES_METHOD → gui.impl.lobby.crew.widget.crew_widget.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.crew.widget.crew_widget.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.widget.crew_widget.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.crew.widget.crew_widget.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget.chain — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.widget.crew_widget — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.crew.widget.crew_widget — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.impl.lobby.crew.widget.crew_widget — EXPOSES_RUNTIME_INSTANCE → renewable_subscription_common.schema._SubscriptionFeaturesSchema (Instance found in module global namespace)
- gui.impl.lobby.crew.widget.crew_widget — IMPORTS → Event (Runtime module namespace reference)
- gui.impl.lobby.crew.widget.crew_widget — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.impl.lobby.crew.widget.crew_widget — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.crew.widget.crew_widget — IMPORTS → gui.shared.utils.decorators (Runtime module namespace reference)
- gui.impl.lobby.crew.widget.crew_widget — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:13Z | runtime_introspection | Read-only REPL inventory: 472 symbols and 455 relationships.
