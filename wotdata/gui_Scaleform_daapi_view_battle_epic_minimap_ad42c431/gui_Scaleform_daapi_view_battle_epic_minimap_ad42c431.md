# gui.Scaleform.daapi.view.battle.epic.minimap runtime API

- Module: gui.Scaleform.daapi.view.battle.epic.minimap
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:28:38Z
- Symbols: 396
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.battle.epic.minimap

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    "AAD", 
    "AccountSettings", 
    "ArenaVehiclesPlugin", 
    "BATTLE_CHAT_COMMAND_NAMES", 
    "BATTLE_MINIMAP_CONSTS", 
    "BigWorld", 
    "CONTROLS", 
    "CTRL_MODE_NAME", 
    "CenteredPersonalEntriesPlugin", 
    "CommandMapping", 
    "DevelopmentRespawnEntriesPlugin", 
    "EPIC_BATTLE_TEAM_ID", 
    "EPIC_MINIMAP_HIT_AREA", 
    "EpicGlobalSettingsPlugin", 
    "EpicMinimapComponent", 
    "EpicMinimapMeta", 
    "EpicMinimapPingPlugin", 
    "EpicTeleportPlugin", 
    "FEEDBACK_EVENT_ID", 
    "GUI", 
    "GlobalSettingsPlugin", 
    "HeadquartersStatusEntriesPlugin", 
    "ID_TO_BASENAME", 
    "IS_DEVELOPMENT", 
    "ISettingsCore", 
    "LAYER_NAMES", 
    "MINIMAP_SCALE_TYPES", 
    "MarkerType", 
    "Math", 
    "PROGRESS_CIRCLE_TYPE", 
    "PersonalEntriesPlugin", 
    "ProtectionZoneEntriesPlugin", 
    "RecoveringVehiclesPlugin", 
    "ReplyState", 
    "RespawningPersonalEntriesPlugin", 
    "SECTOR_STATE_ID", 
    "SectorBaseEntriesPlugin", 
    "SectorOverlayEntriesPlugin", 
    "SectorStatusEntriesPlugin", 
    "SimplePlugin", 
    "StepRepairPointEntriesPlugin", 
    "_ACTIONS", 
    "_C_NAME", 
    "_DOWN_SCALE", 
    "_EMinimapMouseKey", 
    "_EPIC_BASE_PING_RANGE", 
    "_EPIC_HQS", 
    "_EPIC_ICONS", 
    "_EPIC_PROTECTION_ZONE", 
    "_EPIC_TEAM_POINTS", 
    "_EPIC_ZONES", 
    "_FRONT_LINE_DEV_VISUALIZATION_SUPPORTED", 
    "_IS_COORDINATOR", 
    "_LOCATION_PING_RANGE", 
    "_MAX_BASE_SCALE", 
    "_METERS_IN_1X_ZOOM", 
    "_MINI_MINIMAP_HIGHLIGHT_PATH", 
    "_MINI_MINIMAP_SIZE", 
    "_MIN_BASE_SCALE", 
    "_MIN_RANGE_SCALE", 
    "_RESPAWN_VISUALIZATION_ENTRY_1", 
    "_RESPAWN_VISUALIZATION_ENTRY_2", 
    "_RESPAWN_VISUALIZATION_ENTRY_3", 
    "_S_NAME", 
    "_UP_SCALE", 
    "_ZOOM_MODE_MIN", 
    "_ZOOM_MODE_STEP", 
    "_ZOOM_MULTIPLIER_TEXT", 
    "_logger", 
    "absolute_import", 
    "avatar_getter", 
    "common", 
    "decimal_round", 
    "dependency", 
    "getScaleformKey", 
    "logging", 
    "makeMousePositionToEpicWorldPosition", 
    "minimap_utils", 
    "old_div", 
    "os", 
    "plugins", 
    "settings", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AAD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "FROM_NAME", 
    "MINUS_X", 
    "MINUS_Z", 
    "OPPOSITE", 
    "PLUS_X", 
    "PLUS_Z", 
    "RANGE", 
    "TO_COORDINATES", 
    "_AXIS_ALIGNED_DIRECTION__getBoundingBoxSegmentByDirectionInternal", 
    "getBoundingBoxSegmentByDirection", 
    "getBoundingBoxSegmentByDirection3D", 
    "toVector"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AAD._AXIS_ALIGNED_DIRECTION__getBoundingBoxSegmentByDirectionInternal

- Kind: method
- Signature: (bounds, direction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AAD", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bounds", 
      "direction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/coordinate_system.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AAD.getBoundingBoxSegmentByDirection

- Kind: method
- Signature: (bounds, dir)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AAD", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bounds", 
      "dir"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/coordinate_system.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AAD.getBoundingBoxSegmentByDirection3D

- Kind: method
- Signature: (bounds, dir)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AAD", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bounds", 
      "dir"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/coordinate_system.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AAD.toVector

- Kind: method
- Signature: (direction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AAD", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "direction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/coordinate_system.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings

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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings", 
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

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "_ArenaVehiclesPlugin__addEntryToPool", 
    "_ArenaVehiclesPlugin__aoiEstimateRadius", 
    "_ArenaVehiclesPlugin__aoiToFarCallbacksIDs", 
    "_ArenaVehiclesPlugin__canShowVehicleHp", 
    "_ArenaVehiclesPlugin__clearAoIToFarCallback", 
    "_ArenaVehiclesPlugin__clearDestroyCallback", 
    "_ArenaVehiclesPlugin__destroyCallbacksIDs", 
    "_ArenaVehiclesPlugin__destroyDuration", 
    "_ArenaVehiclesPlugin__flagHpMinimap", 
    "_ArenaVehiclesPlugin__flags", 
    "_ArenaVehiclesPlugin__getSpottedAnimation", 
    "_ArenaVehiclesPlugin__handleAoIToFarCallback", 
    "_ArenaVehiclesPlugin__handleDestroyCallback", 
    "_ArenaVehiclesPlugin__handleShowExtendedInfo", 
    "_ArenaVehiclesPlugin__isDestroyImmediately", 
    "_ArenaVehiclesPlugin__isObserver", 
    "_ArenaVehiclesPlugin__isSPG", 
    "_ArenaVehiclesPlugin__onMinimapVehicleAdded", 
    "_ArenaVehiclesPlugin__onMinimapVehicleRemoved", 
    "_ArenaVehiclesPlugin__onTeamChanged", 
    "_ArenaVehiclesPlugin__playSpottedSound", 
    "_ArenaVehiclesPlugin__playerVehicleID", 
    "_ArenaVehiclesPlugin__replayRegistrator", 
    "_ArenaVehiclesPlugin__setActive", 
    "_ArenaVehiclesPlugin__setAlive", 
    "_ArenaVehiclesPlugin__setAoIToFarCallback", 
    "_ArenaVehiclesPlugin__setDestroyCallback", 
    "_ArenaVehiclesPlugin__setDestroyed", 
    "_ArenaVehiclesPlugin__setGUILabel", 
    "_ArenaVehiclesPlugin__setLocationAndMatrix", 
    "_ArenaVehiclesPlugin__showDestroyEntries", 
    "_ArenaVehiclesPlugin__showFeatures", 
    "_ArenaVehiclesPlugin__showMinimapHP", 
    "_ArenaVehiclesPlugin__showVehicleHp", 
    "_ArenaVehiclesPlugin__switchToVehicle", 
    "_ArenaVehiclesPlugin__tempHealthStorage", 
    "_convertSettingToFeatures", 
    "_getDisplayedName", 
    "_getDisplayedVehicleClassTag", 
    "_getGuiPropsName", 
    "_getIsObserver", 
    "_getPlayerVehicleID", 
    "_getSymbolName", 
    "_hideVehicle", 
    "_notifyVehicleAdded", 
    "_notifyVehicleRemoved", 
    "_onMinimapFeedbackReceived", 
    "_onVehicleFeedbackReceived", 
    "_onVehicleHealthChanged", 
    "_setInAoI", 
    "_setVehicleInfo", 
    "_showVehicle", 
    "_skipMarker", 
    "addVehicleInfo", 
    "getVehiclePosition", 
    "invalidateArenaInfo", 
    "invalidatePlayerStatus", 
    "invalidateVehicleStatus", 
    "invalidateVehiclesInfo", 
    "setSettings", 
    "setShowMinimapHP", 
    "start", 
    "stop", 
    "updateControlMode", 
    "updatePositions", 
    "updateSettings", 
    "updateVehiclesInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin", 
    "gui.battle_control.arena_info.interfaces.IVehiclesAndPositionsController"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__addEntryToPool

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "location", 
      "positions"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__clearAoIToFarCallback

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__clearDestroyCallback

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__getSpottedAnimation

- Kind: method
- Signature: (self, entry, isSpotted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entry", 
      "isSpotted"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__handleAoIToFarCallback

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__handleDestroyCallback

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__handleShowExtendedInfo

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__onMinimapVehicleAdded

- Kind: method
- Signature: (self, vProxy, vInfo, guiProps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vProxy", 
      "vInfo", 
      "guiProps"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__onMinimapVehicleRemoved

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__onTeamChanged

- Kind: method
- Signature: (self, teamID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "teamID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__playSpottedSound

- Kind: method
- Signature: (entry)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "entry"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setActive

- Kind: method
- Signature: (self, entry, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entry", 
      "active"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setAlive

- Kind: method
- Signature: (self, vehicleID, entry)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "entry"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setAoIToFarCallback

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setDestroyCallback

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1338, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setDestroyed

- Kind: method
- Signature: (self, vehicleID, entry)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "entry"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setGUILabel

- Kind: method
- Signature: (self, entry, guiLabel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entry", 
      "guiLabel"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setLocationAndMatrix

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "entry", 
      "location", 
      "matrix"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__showFeatures

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__showMinimapHP

- Kind: method
- Signature: (self, showHp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "showHp"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__showVehicleHp

- Kind: method
- Signature: (self, vehicleId, entryId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleId", 
      "entryId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__switchToVehicle

- Kind: method
- Signature: (self, prevCtrlID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prevCtrlID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._convertSettingToFeatures

- Kind: method
- Signature: (self, value, previous, settingsType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "value", 
      "previous", 
      "settingsType"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._getDisplayedName

- Kind: method
- Signature: (self, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vInfo"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._getDisplayedVehicleClassTag

- Kind: method
- Signature: (self, vInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vInfo"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._getGuiPropsName

- Kind: method
- Signature: (self, guiProps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "guiProps"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._getIsObserver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1098, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._getPlayerVehicleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1095, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._getSymbolName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._hideVehicle

- Kind: method
- Signature: (self, entry)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entry"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._notifyVehicleAdded

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1089, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._notifyVehicleRemoved

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._onMinimapFeedbackReceived

- Kind: method
- Signature: (self, eventID, entityID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventID", 
      "entityID", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._onVehicleFeedbackReceived

- Kind: method
- Signature: (self, eventID, vehicleID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventID", 
      "vehicleID", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._onVehicleHealthChanged

- Kind: method
- Signature: (self, vehicleID, currH, maxH)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "currH", 
      "maxH"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._setInAoI

- Kind: method
- Signature: (self, entry, isInAoI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entry", 
      "isInAoI"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._setVehicleInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "entry", 
      "vInfo", 
      "guiProps", 
      "isSpotted"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._showVehicle

- Kind: method
- Signature: (self, vehicleID, location)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "location"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._skipMarker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vInfo", 
      "vProxy"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.addVehicleInfo

- Kind: method
- Signature: (self, vo, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vo", 
      "arenaDP"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 967, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.getVehiclePosition

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1037, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.invalidateArenaInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 935, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.invalidatePlayerStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "flags", 
      "vInfoVO", 
      "arenaDP"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1025, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.invalidateVehicleStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "flags", 
      "vInfoVO", 
      "arenaDP"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1016, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.invalidateVehiclesInfo

- Kind: method
- Signature: (self, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaDP"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 938, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.setSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 894, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.setShowMinimapHP

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 912, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 828, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.updateControlMode

- Kind: method
- Signature: (self, mode, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mode", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 886, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.updatePositions

- Kind: method
- Signature: (self, iterator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "iterator"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 1049, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.updateSettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 915, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.updateVehiclesInfo

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updated", 
      "arenaDP"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 991, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.BATTLE_CHAT_COMMAND_NAMES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "AFFIRMATIVE", 
    "ATTACKING_BASE", 
    "ATTACKING_ENEMY", 
    "ATTACKING_ENEMY_WITH_SPG", 
    "ATTACKING_OBJECTIVE", 
    "ATTACK_BASE", 
    "ATTACK_ENEMY", 
    "ATTACK_OBJECTIVE", 
    "ATTENTION_TO_POSITION", 
    "CANCEL_REPLY", 
    "CLEAR_CHAT_COMMANDS", 
    "COMMENDATION", 
    "CONFIRM", 
    "DEFENDING_BASE", 
    "DEFENDING_OBJECTIVE", 
    "DEFEND_BASE", 
    "DEFEND_OBJECTIVE", 
    "EPIC_GLOBAL_CENTER", 
    "EPIC_GLOBAL_EAST", 
    "EPIC_GLOBAL_HQ_ATK", 
    "EPIC_GLOBAL_HQ_DEF", 
    "EPIC_GLOBAL_SAVE_TANKS_ATK", 
    "EPIC_GLOBAL_SAVE_TANKS_DEF", 
    "EPIC_GLOBAL_TIME_ATK", 
    "EPIC_GLOBAL_TIME_DEF", 
    "EPIC_GLOBAL_WEST", 
    "EVENT_CHAT_1", 
    "EVENT_CHAT_1_EX", 
    "EVENT_CHAT_2", 
    "EVENT_CHAT_2_EX", 
    "EVENT_CHAT_3", 
    "EVENT_CHAT_3_EX", 
    "EVENT_CHAT_4", 
    "EVENT_CHAT_4_EX", 
    "EVENT_CHAT_5", 
    "EVENT_CHAT_5_EX", 
    "EVENT_CHAT_6", 
    "EVENT_CHAT_6_EX", 
    "EVENT_CHAT_7", 
    "EVENT_CHAT_7_EX", 
    "FLAG_POINT", 
    "GOING_THERE", 
    "HELPME", 
    "MOVE_TO_TARGET_POINT", 
    "MOVING_TO_TARGET_POINT", 
    "NAVIGATION_POINT", 
    "NEGATIVE", 
    "OVERHEATEDGUN", 
    "POSITIVE", 
    "PREBATTLE_WAYPOINT", 
    "RELOADINGGUN", 
    "RELOADING_CASSETE", 
    "RELOADING_READY", 
    "RELOADING_READY_CASSETE", 
    "RELOADING_UNAVAILABLE", 
    "REPLY", 
    "SHOOTING_POINT", 
    "SOS", 
    "SPG_AIM_AREA", 
    "SUPPORTING_ALLY", 
    "THANKS", 
    "TURNBACK", 
    "VEHICLE_SPOTPOINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.BATTLE_MINIMAP_CONSTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "MODE_ATTENTION_TO", 
    "MODE_GOING_THERE", 
    "SCENARIO_EVENT_ALERT", 
    "SCENARIO_EVENT_EFFECT", 
    "SET_POINT_NUMBER", 
    "SET_STATE", 
    "STATE_ACTIVE", 
    "STATE_ATTACK", 
    "STATE_DEFAULT", 
    "STATE_IDLE", 
    "STATE_NOT_ACTIVE", 
    "STATE_REPLY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.CONTROLS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BACK_DRAFT_INVERSION", 
    "KEYBOARD", 
    "KEYBOARD_IMPORTANT_BINDS", 
    "MOUSE_ARCADE_SENS", 
    "MOUSE_ASSIST_AIM_SENS", 
    "MOUSE_FREECAM_SENS", 
    "MOUSE_HORZ_INVERSION", 
    "MOUSE_SNIPER_SENS", 
    "MOUSE_STRATEGIC_SENS", 
    "MOUSE_VERT_INVERSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.CTRL_MODE_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.CenteredPersonalEntriesPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_CenteredPersonalEntriesPlugin__centerMapBasedOnMode", 
    "_CenteredPersonalEntriesPlugin__mode", 
    "_CenteredPersonalEntriesPlugin__savedEntry", 
    "_getPostmortemCenterEntry", 
    "initControlMode", 
    "updateControlMode"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.epic.minimap.RespawningPersonalEntriesPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.CenteredPersonalEntriesPlugin._CenteredPersonalEntriesPlugin__centerMapBasedOnMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.CenteredPersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.CenteredPersonalEntriesPlugin._getPostmortemCenterEntry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.CenteredPersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.CenteredPersonalEntriesPlugin.initControlMode

- Kind: method
- Signature: (self, mode, available)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.CenteredPersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mode", 
      "available"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.CenteredPersonalEntriesPlugin.updateControlMode

- Kind: method
- Signature: (self, mode, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.CenteredPersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mode", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 347, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.DevelopmentRespawnEntriesPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_DevelopmentRespawnEntriesPlugin__addRPEntry", 
    "_DevelopmentRespawnEntriesPlugin__markers", 
    "_DevelopmentRespawnEntriesPlugin__onFrontLineInfoUpdated", 
    "fini", 
    "start"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.DevelopmentRespawnEntriesPlugin._DevelopmentRespawnEntriesPlugin__addRPEntry

- Kind: method
- Signature: (self, symbol, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.DevelopmentRespawnEntriesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "symbol", 
      "pos"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.DevelopmentRespawnEntriesPlugin._DevelopmentRespawnEntriesPlugin__onFrontLineInfoUpdated

- Kind: method
- Signature: (self, frontlinePoints, attackerIntruder, defenderIntruder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.DevelopmentRespawnEntriesPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "frontlinePoints", 
      "attackerIntruder", 
      "defenderIntruder"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 752, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.DevelopmentRespawnEntriesPlugin.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.DevelopmentRespawnEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.DevelopmentRespawnEntriesPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.DevelopmentRespawnEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 738, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EPIC_BATTLE_TEAM_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "TEAM_ATTACKER", 
    "TEAM_DEFENDER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EPIC_MINIMAP_HIT_AREA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicGlobalSettingsPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_toogleVisible"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicGlobalSettingsPlugin._toogleVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicGlobalSettingsPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 786, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_EpicMinimapComponent__calculateRangeScale", 
    "_EpicMinimapComponent__onSettingsApplied", 
    "_EpicMinimapComponent__settingsCore", 
    "_EpicMinimapComponent__updateMapShortcutLabel", 
    "_EpicMinimapComponent__zoomText", 
    "_createFlashComponent", 
    "_dispose", 
    "_getMaxZoomMode", 
    "_populate", 
    "_processMinimapSize", 
    "_setupPlugins", 
    "changeMinimapZoom", 
    "getCenterPosition", 
    "getPositionOfEntry", 
    "getRangeScale", 
    "getVisualBounds", 
    "getZoomMode", 
    "onZoomModeChanged", 
    "setEntryParameters", 
    "setMinimapCenterEntry", 
    "updateSectorStates", 
    "updateZoomMode"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.EpicMinimapMeta.EpicMinimapMeta"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent._EpicMinimapComponent__calculateRangeScale

- Kind: method
- Signature: (self, minScale, maxScale, current)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "minScale", 
      "maxScale", 
      "current"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent._EpicMinimapComponent__onSettingsApplied

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent._EpicMinimapComponent__updateMapShortcutLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent._EpicMinimapComponent__zoomText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent._createFlashComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent._getMaxZoomMode

- Kind: method
- Signature: (self, bl, tr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "bl", 
      "tr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent._processMinimapSize

- Kind: method
- Signature: (self, minSize, maxSize)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "minSize", 
      "maxSize"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent._setupPlugins

- Kind: method
- Signature: (self, arenaVisitor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaVisitor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent.changeMinimapZoom

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent.getCenterPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent.getPositionOfEntry

- Kind: method
- Signature: (self, vID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent.getRangeScale

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent.getVisualBounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent.getZoomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent.onZoomModeChanged

- Kind: method
- Signature: (self, change)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "change"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent.setEntryParameters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "entryId", 
      "doClip", 
      "scaleType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "2"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent.setMinimapCenterEntry

- Kind: method
- Signature: (self, entryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent.updateSectorStates

- Kind: method
- Signature: (self, states)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "states"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent.updateZoomMode

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "as_setMapDimensionsS", 
    "as_setMapShortcutKeyCodeS", 
    "as_setZoomModeS", 
    "as_updateSectorStateStatsS", 
    "onZoomModeChanged"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapMeta.as_setMapDimensionsS

- Kind: method
- Signature: (self, widthPx, heightPx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "widthPx", 
      "heightPx"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/EpicMinimapMeta.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapMeta.as_setMapShortcutKeyCodeS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/EpicMinimapMeta.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapMeta.as_setZoomModeS

- Kind: method
- Signature: (self, mode, modeText)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mode", 
      "modeText"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/EpicMinimapMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapMeta.as_updateSectorStateStatsS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/EpicMinimapMeta.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapMeta.onZoomModeChanged

- Kind: method
- Signature: (self, change)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "change"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/EpicMinimapMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_EpicMinimapPingPlugin__getNearestBaseForPosition", 
    "_EpicMinimapPingPlugin__getNearestHQForPosition", 
    "_EpicMinimapPingPlugin__make3DPingHQ", 
    "_EpicMinimapPingPlugin__onSectorBaseAdded", 
    "_getClickPosition", 
    "_getIdByBaseNumber", 
    "_onPlayerMissionUpdated", 
    "_processCommandByPosition", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.plugins.MinimapPingPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin._EpicMinimapPingPlugin__getNearestBaseForPosition

- Kind: method
- Signature: (self, clickPos, range_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clickPos", 
      "range_"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 1077, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin._EpicMinimapPingPlugin__getNearestHQForPosition

- Kind: method
- Signature: (self, clickPos, range_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "clickPos", 
      "range_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 1063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin._EpicMinimapPingPlugin__make3DPingHQ

- Kind: method
- Signature: (self, commands, bases)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "commands", 
      "bases"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 1044, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin._EpicMinimapPingPlugin__onSectorBaseAdded

- Kind: method
- Signature: (self, sectorBase)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sectorBase"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 1060, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin._getClickPosition

- Kind: method
- Signature: (self, x, y)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "x", 
      "y"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 1011, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin._getIdByBaseNumber

- Kind: method
- Signature: (self, team, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "team", 
      "number"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 1019, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin._onPlayerMissionUpdated

- Kind: method
- Signature: (self, mission, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mission", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 1004, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin._processCommandByPosition

- Kind: method
- Signature: (self, commands, locationCommand, position, minimapScaleIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "commands", 
      "locationCommand", 
      "position", 
      "minimapScaleIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 1023, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 997, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicTeleportPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "onMinimapClicked"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.EpicTeleportPlugin.onMinimapClicked

- Kind: method
- Signature: (self, x, y, buttonIdx, minimapScaleIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.EpicTeleportPlugin", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "buttonIdx", 
      "minimapScaleIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 1102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.FEEDBACK_EVENT_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 84, 
  "attribute_names": [
    "DAMAGE_LOG_SUMMARY", 
    "DEFENDER_BONUS", 
    "DESTRUCTIBLES_DEFENDED", 
    "DESTRUCTIBLE_DAMAGED", 
    "DESTRUCTIBLE_DESTROYED", 
    "ENEMY_DAMAGED_DEVICE_PLAYER", 
    "ENEMY_DAMAGED_HP_PLAYER", 
    "ENEMY_SECTOR_CAPTURED", 
    "ENTITY_IN_FOCUS", 
    "EQUIPMENT_TIMER_EXPIRED", 
    "HIDE_VEHICLE_DAMAGES_DEVICES", 
    "ILLUMINATION_FLARE_SPOTTED_MARKER", 
    "INSPIRE_ASSIST", 
    "LS_GAMEPLAY_ACTION", 
    "LS_NO_HIT", 
    "MINIMAP_MARK_BASE", 
    "MINIMAP_MARK_CELL", 
    "MINIMAP_MARK_OBJECTIVE", 
    "MINIMAP_MARK_POSITION", 
    "MINIMAP_SHOW_MARKER", 
    "PLAYER_ASSIST_TO_KILL_ENEMY", 
    "PLAYER_ASSIST_TO_STUN_ENEMY", 
    "PLAYER_BLOCKED_CAPTURE", 
    "PLAYER_CAPTURED_BASE", 
    "PLAYER_DAMAGED_DEVICE_ENEMY", 
    "PLAYER_DAMAGED_HP_ENEMY", 
    "PLAYER_DROPPED_CAPTURE", 
    "PLAYER_KILLED_ENEMY", 
    "PLAYER_SPOTTED_ENEMY", 
    "PLAYER_STUN_ENEMIES", 
    "PLAYER_USED_ARMOR", 
    "POSTMORTEM_SUMMARY", 
    "SHOW_VEHICLE_DAMAGES_DEVICES", 
    "SMOKE_ASSIST", 
    "TARGET_DESIGNATOR_SPOTTED_MARKER", 
    "VEHICLE_ACTIVE_GUN_CHANGED", 
    "VEHICLE_AGGRESSIVE_DETECTION", 
    "VEHICLE_ALLY_SUPPORT", 
    "VEHICLE_AOE_HEAL", 
    "VEHICLE_AOE_INSPIRE", 
    "VEHICLE_ARMOR_MISSED", 
    "VEHICLE_ARMOR_PIERCED", 
    "VEHICLE_ARMOR_SCREEN_BLOCKED", 
    "VEHICLE_ATTRS_CHANGED", 
    "VEHICLE_BERSERK", 
    "VEHICLE_CONCENTRATION", 
    "VEHICLE_CRITICAL_HIT", 
    "VEHICLE_CRITICAL_HIT_CHASSIS", 
    "VEHICLE_CRITICAL_HIT_CHASSIS_PIERCED", 
    "VEHICLE_CUSTOM_MARKER", 
    "VEHICLE_DEAD", 
    "VEHICLE_DEBUFF", 
    "VEHICLE_DETECTED", 
    "VEHICLE_FAST_RECHARGE", 
    "VEHICLE_FRONTLINE_REGENERATION_KIT_ACTIVE", 
    "VEHICLE_FRONTLINE_STEALTH_RADAR_ACTIVE", 
    "VEHICLE_HAS_AMMO", 
    "VEHICLE_HEALTH", 
    "VEHICLE_HEALTH_ADDED", 
    "VEHICLE_HEAL_POINT", 
    "VEHICLE_HIT", 
    "VEHICLE_HUNTER", 
    "VEHICLE_INSPIRE", 
    "VEHICLE_JUGGERNAUT", 
    "VEHICLE_MARCH", 
    "VEHICLE_PASSIVE_ENGINEERING", 
    "VEHICLE_POINT_RECON", 
    "VEHICLE_RECOVERY_CANCELED", 
    "VEHICLE_RECOVERY_KEY_PRESSED", 
    "VEHICLE_RECOVERY_STATE_UPDATE", 
    "VEHICLE_RED_LINE", 
    "VEHICLE_REPAIR_POINT", 
    "VEHICLE_RICOCHET", 
    "VEHICLE_RISKY_ATTACK_BUFF", 
    "VEHICLE_RISKY_ATTACK_HEAL", 
    "VEHICLE_SHOW_MARKER", 
    "VEHICLE_SHOW_MESSAGE", 
    "VEHICLE_SIGHT_POINTER_SPOTTED", 
    "VEHICLE_SNIPER", 
    "VEHICLE_STUN", 
    "VEHICLE_SURE_SHOT", 
    "VEHICLE_TRACK_BLOCKED", 
    "VEHICLE_VISIBILITY_CHANGED", 
    "VEHICLE_WHEEL_BLOCKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_AccountSettingsClass", 
    "_GlobalSettingsPlugin__canChangeAlpha", 
    "_GlobalSettingsPlugin__handleKey", 
    "_GlobalSettingsPlugin__handleMinimapCmd", 
    "_GlobalSettingsPlugin__handleRepeatKeyEvent", 
    "_GlobalSettingsPlugin__setSizeByStep", 
    "_GlobalSettingsPlugin__updateAlpha", 
    "_changeSizeSettings", 
    "_currentSizeSettings", 
    "_isVisible", 
    "_saveSettings", 
    "_sizeIndex", 
    "_toogleVisible", 
    "applyNewSize", 
    "setSettings", 
    "start", 
    "stop", 
    "updateSettings"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin._GlobalSettingsPlugin__handleKey

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/minimap.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin._GlobalSettingsPlugin__handleMinimapCmd

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/minimap.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin._GlobalSettingsPlugin__handleRepeatKeyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/minimap.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin._GlobalSettingsPlugin__setSizeByStep

- Kind: method
- Signature: (self, step)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "step"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/minimap.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin._GlobalSettingsPlugin__updateAlpha

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/minimap.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin._changeSizeSettings

- Kind: method
- Signature: (self, newSizeSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newSizeSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/minimap.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin._saveSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/minimap.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin._toogleVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/minimap.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin.applyNewSize

- Kind: method
- Signature: (self, sizeIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sizeIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/minimap.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin.setSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/minimap.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/minimap.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/minimap.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin.updateSettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/classic/minimap.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_HeadquartersStatusEntriesPlugin__addHQEntry", 
    "_HeadquartersStatusEntriesPlugin__hasActiveCommit", 
    "_HeadquartersStatusEntriesPlugin__hqsDict", 
    "_HeadquartersStatusEntriesPlugin__onActionAddedToMarkerReceived", 
    "_HeadquartersStatusEntriesPlugin__onDestructibleEntityAdded", 
    "_HeadquartersStatusEntriesPlugin__onDestructibleEntityHealthChanged", 
    "_HeadquartersStatusEntriesPlugin__onMinimapFeedbackReceived", 
    "_HeadquartersStatusEntriesPlugin__onRemoveCommandReceived", 
    "_HeadquartersStatusEntriesPlugin__onReplyFeedbackReceived", 
    "_HeadquartersStatusEntriesPlugin__symbolAlly", 
    "_HeadquartersStatusEntriesPlugin__symbolEnemy", 
    "fini", 
    "start"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__addHQEntry

- Kind: method
- Signature: (self, symbol, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "symbol", 
      "position"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__onActionAddedToMarkerReceived

- Kind: method
- Signature: (self, senderID, hqId, duration, cmdName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "senderID", 
      "hqId", 
      "duration", 
      "cmdName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 689, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__onDestructibleEntityAdded

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 652, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__onDestructibleEntityHealthChanged

- Kind: method
- Signature: (self, destructibleEntityID, newHealth, maxHealth, atkID, atkReason, hitFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "destructibleEntityID", 
      "newHealth", 
      "maxHealth", 
      "atkID", 
      "atkReason", 
      "hitFlags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 667, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__onMinimapFeedbackReceived

- Kind: method
- Signature: (self, eventID, entityID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventID", 
      "entityID", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 685, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__onRemoveCommandReceived

- Kind: method
- Signature: (self, removeID, markerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "removeID", 
      "markerType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 722, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__onReplyFeedbackReceived

- Kind: method
- Signature: (self, ucmdID, replierID, markerType, oldReplyCount, newReplyCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "ucmdID", 
      "replierID", 
      "markerType", 
      "oldReplyCount", 
      "newReplyCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 705, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 637, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restartApproved", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmators"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "overrideDict", 
      "disableStorages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore"
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.LAYER_NAMES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "DIALOGS", 
    "FOCUS_ORDER", 
    "FULLSCREEN_WINDOWS", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "LAYER_ORDER", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUBVIEW", 
    "SYSTEM_MESSAGES", 
    "TOOL_TIPS", 
    "TOP_SUB_VIEW", 
    "UNDEFINED", 
    "VIEWS", 
    "WAITING", 
    "WINDOWS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.MINIMAP_SCALE_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ADAPTED_SCALE", 
    "NATIVE", 
    "NO_SCALE", 
    "PROPORTIONAL", 
    "REAL_SCALE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.MarkerType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BASE_MARKER_TYPE", 
    "HEADQUARTER_MARKER_TYPE", 
    "INVALID_MARKER_TYPE", 
    "LOCATION_MARKER_TYPE", 
    "NON_INTERACTIVE", 
    "TARGET_POINT_MARKER_TYPE", 
    "VEHICLE_MARKER_TYPE", 
    "ZONE_MARKER_TYPE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getEnumValueByName"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.MarkerType.getEnumValueByName

- Kind: method
- Signature: (markerTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.MarkerType", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "markerTypeName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/chat_commands_consts.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PROGRESS_CIRCLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "RESUPPLY_CIRCLE", 
    "SECTOR_BASE_CIRCLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 70, 
  "attribute_names": [
    "_PersonalEntriesPlugin__addDrawRangeCircle", 
    "_PersonalEntriesPlugin__addMaxViewRangeCircle", 
    "_PersonalEntriesPlugin__addMinSpottingRangeCircle", 
    "_PersonalEntriesPlugin__addViewRangeCircle", 
    "_PersonalEntriesPlugin__animationID", 
    "_PersonalEntriesPlugin__cameraID", 
    "_PersonalEntriesPlugin__cameraIDs", 
    "_PersonalEntriesPlugin__circlesID", 
    "_PersonalEntriesPlugin__circlesVisibilityState", 
    "_PersonalEntriesPlugin__clearYawLimit", 
    "_PersonalEntriesPlugin__createCameraEntries", 
    "_PersonalEntriesPlugin__deadPointID", 
    "_PersonalEntriesPlugin__defaultViewRangeCircleSize", 
    "_PersonalEntriesPlugin__hideDirectionLine", 
    "_PersonalEntriesPlugin__isAlive", 
    "_PersonalEntriesPlugin__isAwaitingRespawn", 
    "_PersonalEntriesPlugin__isObserver", 
    "_PersonalEntriesPlugin__killerVehicleID", 
    "_PersonalEntriesPlugin__onKillerVisionEnter", 
    "_PersonalEntriesPlugin__onKillerVisionExit", 
    "_PersonalEntriesPlugin__onMinimapFeedbackReceived", 
    "_PersonalEntriesPlugin__onPostMortemSwitched", 
    "_PersonalEntriesPlugin__onRespawnBaseMoving", 
    "_PersonalEntriesPlugin__playerVehicleID", 
    "_PersonalEntriesPlugin__removeAllCircles", 
    "_PersonalEntriesPlugin__removeDrawRangeCircle", 
    "_PersonalEntriesPlugin__removeMaxViewRangeCircle", 
    "_PersonalEntriesPlugin__removeMinSpottingRangeCircle", 
    "_PersonalEntriesPlugin__removeViewRangeCircle", 
    "_PersonalEntriesPlugin__setupYawLimit", 
    "_PersonalEntriesPlugin__showDirectionLine", 
    "_PersonalEntriesPlugin__updateCameraEntries", 
    "_PersonalEntriesPlugin__updateViewPointEntry", 
    "_PersonalEntriesPlugin__updateViewRangeCircle", 
    "_PersonalEntriesPlugin__viewPointID", 
    "_PersonalEntriesPlugin__yawLimits", 
    "_calcCircularVisionRadius", 
    "_canShowDirectionLine", 
    "_canShowDrawRangeCircle", 
    "_canShowMaxViewRangeCircle", 
    "_canShowMinSpottingRangeCircle", 
    "_canShowViewRangeCircle", 
    "_enableCameraEntryInCtrlMode", 
    "_getAnimationID", 
    "_getCameraIDs", 
    "_getDeadPointID", 
    "_getIsObserver", 
    "_getPlayerVehicleID", 
    "_getSelectedCameraID", 
    "_getViewPointID", 
    "_getViewRangeCirclesID", 
    "_getViewRangeRadius", 
    "_hideMarkup", 
    "_invalidateMarkup", 
    "_isAlive", 
    "_onVehicleFeedbackReceived", 
    "_onVehicleStateUpdated", 
    "_updateCirlcesState", 
    "_updateDeadPointEntry", 
    "_updateDirectionLine", 
    "_updateYawLimits", 
    "clearCamera", 
    "initControlMode", 
    "setDefaultViewRangeCircleSize", 
    "setSettings", 
    "start", 
    "stop", 
    "updateControlMode", 
    "updateSettings", 
    "updateVehiclesInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin", 
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__addDrawRangeCircle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 686, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__addMaxViewRangeCircle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 705, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__addMinSpottingRangeCircle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 723, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__addViewRangeCircle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 742, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__clearYawLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 786, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__createCameraEntries

- Kind: method
- Signature: (self, *modes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24679, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__hideDirectionLine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__onKillerVisionEnter

- Kind: method
- Signature: (self, killerVehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "killerVehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__onKillerVisionExit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__onMinimapFeedbackReceived

- Kind: method
- Signature: (self, eventID, entityID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventID", 
      "entityID", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 659, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__onPostMortemSwitched

- Kind: method
- Signature: (self, noRespawnPossible, respawnAvailable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__onRespawnBaseMoving

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 652, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__removeAllCircles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 761, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__removeDrawRangeCircle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 699, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__removeMaxViewRangeCircle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 717, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__removeMinSpottingRangeCircle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__removeViewRangeCircle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 755, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__setupYawLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__showDirectionLine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__updateCameraEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 412, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__updateViewPointEntry

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__updateViewRangeCircle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._calcCircularVisionRadius

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 665, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._canShowDirectionLine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._canShowDrawRangeCircle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 628, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._canShowMaxViewRangeCircle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 622, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._canShowMinSpottingRangeCircle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._canShowViewRangeCircle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 619, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._enableCameraEntryInCtrlMode

- Kind: method
- Signature: (self, ctrlMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctrlMode"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._getAnimationID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._getCameraIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._getDeadPointID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 506, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._getIsObserver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 524, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._getPlayerVehicleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._getSelectedCameraID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._getViewPointID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._getViewRangeCirclesID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._getViewRangeRadius

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 671, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._hideMarkup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._invalidateMarkup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceInvalidate"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 542, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._isAlive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 521, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._onVehicleFeedbackReceived

- Kind: method
- Signature: (self, eventID, _, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventID", 
      "_", 
      "__"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 674, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._updateCirlcesState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 637, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._updateDeadPointEntry

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "active"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._updateDirectionLine

- Kind: method
- Signature: (self, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "active"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._updateYawLimits

- Kind: method
- Signature: (self, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "active"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin.clearCamera

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin.initControlMode

- Kind: method
- Signature: (self, mode, available)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mode", 
      "available"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin.setDefaultViewRangeCircleSize

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin.setSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin.updateControlMode

- Kind: method
- Signature: (self, mode, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mode", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin.updateSettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin.updateVehiclesInfo

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updated", 
      "arenaDP"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/plugins.py", 
    "first_line": 610, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ProtectionZoneEntriesPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_ProtectionZoneEntriesPlugin__addProtectionZoneEntry", 
    "_ProtectionZoneEntriesPlugin__onProtZoneAdded", 
    "_ProtectionZoneEntriesPlugin__personalTeam", 
    "_symbol", 
    "_zonesDict", 
    "fini", 
    "start"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ProtectionZoneEntriesPlugin._ProtectionZoneEntriesPlugin__addProtectionZoneEntry

- Kind: method
- Signature: (self, symbol, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ProtectionZoneEntriesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "symbol", 
      "position"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ProtectionZoneEntriesPlugin._ProtectionZoneEntriesPlugin__onProtZoneAdded

- Kind: method
- Signature: (self, protZone, center, bounds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ProtectionZoneEntriesPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "protZone", 
      "center", 
      "bounds"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ProtectionZoneEntriesPlugin.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ProtectionZoneEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 883, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ProtectionZoneEntriesPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.ProtectionZoneEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 868, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.RecoveringVehiclesPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_RecoveringVehiclesPlugin__arena_onVehicleRecovered", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.plugins.ArenaVehiclesPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.RecoveringVehiclesPlugin._RecoveringVehiclesPlugin__arena_onVehicleRecovered

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.RecoveringVehiclesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 264, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.RecoveringVehiclesPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.RecoveringVehiclesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.RecoveringVehiclesPlugin.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.RecoveringVehiclesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.ReplyState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CAN_CANCEL_REPLY", 
    "CAN_CONFIRM", 
    "CAN_REPLY", 
    "CAN_RESPOND", 
    "NO_REPLY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.RespawningPersonalEntriesPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "RESPAWN_MODES", 
    "_RespawningPersonalEntriesPlugin__lastCtrlMode", 
    "_enableCameraEntryInCtrlMode", 
    "_invalidateMarkup", 
    "_updateCirlcesState", 
    "initControlMode", 
    "updateControlMode", 
    "updateSettings"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.plugins.PersonalEntriesPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.RespawningPersonalEntriesPlugin._enableCameraEntryInCtrlMode

- Kind: method
- Signature: (self, ctrlMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.RespawningPersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctrlMode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.RespawningPersonalEntriesPlugin._invalidateMarkup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.RespawningPersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceInvalidate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.RespawningPersonalEntriesPlugin._updateCirlcesState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.RespawningPersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 330, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.RespawningPersonalEntriesPlugin.initControlMode

- Kind: method
- Signature: (self, mode, available)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.RespawningPersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mode", 
      "available"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.RespawningPersonalEntriesPlugin.updateControlMode

- Kind: method
- Signature: (self, mode, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.RespawningPersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mode", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.RespawningPersonalEntriesPlugin.updateSettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.RespawningPersonalEntriesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_SectorBaseEntriesPlugin__addPointEntry", 
    "_SectorBaseEntriesPlugin__hasActiveCommit", 
    "_SectorBaseEntriesPlugin__markerIDs", 
    "_SectorBaseEntriesPlugin__onActionAddedToObjectiveMarkerReceived", 
    "_SectorBaseEntriesPlugin__onRemoveCommandReceived", 
    "_SectorBaseEntriesPlugin__onReplyFeedbackReceived", 
    "_SectorBaseEntriesPlugin__onSectorBaseAdded", 
    "_SectorBaseEntriesPlugin__onSectorBaseCaptured", 
    "_SectorBaseEntriesPlugin__onSectorBasePointsUpdate", 
    "_SectorBaseEntriesPlugin__personalTeam", 
    "_SectorBaseEntriesPlugin__symbolAlly", 
    "_SectorBaseEntriesPlugin__symbolEnemy", 
    "fini", 
    "start"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__addPointEntry

- Kind: method
- Signature: (self, symbol, sectorBase)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "symbol", 
      "sectorBase"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__onActionAddedToObjectiveMarkerReceived

- Kind: method
- Signature: (self, senderID, commandID, markerType, objectID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "senderID", 
      "commandID", 
      "markerType", 
      "objectID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 470, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__onRemoveCommandReceived

- Kind: method
- Signature: (self, removeID, markerType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "removeID", 
      "markerType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__onReplyFeedbackReceived

- Kind: method
- Signature: (self, ucmdID, replierID, markerType, oldReplyCount, newReplyCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "ucmdID", 
      "replierID", 
      "markerType", 
      "oldReplyCount", 
      "newReplyCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__onSectorBaseAdded

- Kind: method
- Signature: (self, sectorBase)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sectorBase"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 434, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__onSectorBaseCaptured

- Kind: method
- Signature: (self, baseId, isPlayerTeam)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "baseId", 
      "isPlayerTeam"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__onSectorBasePointsUpdate

- Kind: method
- Signature: (self, baseId, isPlayerTeam, points, capturingStopped, invadersCount, expectedCaptureTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "baseId", 
      "isPlayerTeam", 
      "points", 
      "capturingStopped", 
      "invadersCount", 
      "expectedCaptureTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 419, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 395, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SectorOverlayEntriesPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_SectorOverlayEntriesPlugin__onOverlayTriggered", 
    "_SectorOverlayEntriesPlugin__onRespawnVisibility", 
    "_onPlayerSectorGroupChanged", 
    "fini", 
    "start"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.epic.minimap.SectorStatusEntriesPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SectorOverlayEntriesPlugin._SectorOverlayEntriesPlugin__onOverlayTriggered

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SectorOverlayEntriesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 962, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SectorOverlayEntriesPlugin._SectorOverlayEntriesPlugin__onRespawnVisibility

- Kind: method
- Signature: (self, visible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SectorOverlayEntriesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "visible"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 966, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SectorOverlayEntriesPlugin._onPlayerSectorGroupChanged

- Kind: method
- Signature: (self, newSectorGroupID, isAllowed, oldSectorGroupID, wasAllowed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SectorOverlayEntriesPlugin", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "newSectorGroupID", 
      "isAllowed", 
      "oldSectorGroupID", 
      "wasAllowed"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 959, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SectorOverlayEntriesPlugin.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SectorOverlayEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 949, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SectorOverlayEntriesPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SectorOverlayEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 938, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SectorStatusEntriesPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_SectorStatusEntriesPlugin__addZoneEntry", 
    "_SectorStatusEntriesPlugin__onSectorGroupUpdated", 
    "_SectorStatusEntriesPlugin__personalTeam", 
    "_onPlayerSectorGroupChanged", 
    "_posDict", 
    "_symbol", 
    "_zonesDict", 
    "fini", 
    "start"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SectorStatusEntriesPlugin._SectorStatusEntriesPlugin__addZoneEntry

- Kind: method
- Signature: (self, symbol, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SectorStatusEntriesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "symbol", 
      "position"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SectorStatusEntriesPlugin._SectorStatusEntriesPlugin__onSectorGroupUpdated

- Kind: method
- Signature: (self, sectorGroupId, state, center, bounds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SectorStatusEntriesPlugin", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "sectorGroupId", 
      "state", 
      "center", 
      "bounds"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SectorStatusEntriesPlugin._onPlayerSectorGroupChanged

- Kind: method
- Signature: (self, newSectorGroupID, isAllowed, oldSectorGroupID, wasAllowed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SectorStatusEntriesPlugin", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "newSectorGroupID", 
      "isAllowed", 
      "oldSectorGroupID", 
      "wasAllowed"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 549, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SectorStatusEntriesPlugin.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SectorStatusEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 542, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SectorStatusEntriesPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SectorStatusEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_addEntry", 
    "_arenaDP", 
    "_arenaVisitor", 
    "_ctrlMode", 
    "_ctrlVehicleID", 
    "_delEntry", 
    "_invoke", 
    "_isInArcadeMode", 
    "_isInArtyMode", 
    "_isInFreeCamMode", 
    "_isInPostmortemMode", 
    "_isInRespawnDeath", 
    "_isInStrategicMode", 
    "_isInVideoMode", 
    "_isVehicleSelection", 
    "_move", 
    "_playSound2D", 
    "_setActive", 
    "_setMatrix", 
    "applyNewSize", 
    "fini", 
    "init", 
    "initControlMode", 
    "onMinimapClicked", 
    "sessionProvider", 
    "setSettings", 
    "settingsCore", 
    "updateControlMode", 
    "updateSettings"
  ], 
  "bases": [
    "gui.shared.utils.plugins.IPlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._addEntry

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "symbol", 
      "container", 
      "matrix", 
      "active", 
      "transformProps"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False", 
      "<default:__builtin__.long>"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._delEntry

- Kind: method
- Signature: (self, entryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._invoke

- Kind: method
- Signature: (self, entryID, name, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entryID", 
      "name"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._isInArcadeMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._isInArtyMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._isInFreeCamMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._isInPostmortemMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._isInRespawnDeath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._isInStrategicMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._isInVideoMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._isVehicleSelection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._move

- Kind: method
- Signature: (self, entryID, container)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entryID", 
      "container"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._playSound2D

- Kind: method
- Signature: (self, soundID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "soundID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._setActive

- Kind: method
- Signature: (self, entryID, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entryID", 
      "active"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._setMatrix

- Kind: method
- Signature: (self, entryID, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entryID", 
      "matrix"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin.applyNewSize

- Kind: method
- Signature: (self, sizeIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sizeIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin.init

- Kind: method
- Signature: (self, arenaVisitor, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaVisitor", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin.initControlMode

- Kind: method
- Signature: (self, mode, available)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mode", 
      "available"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin.onMinimapClicked

- Kind: method
- Signature: (self, x, y, buttonIdx, minimapScaleIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "buttonIdx", 
      "minimapScaleIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin.setSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin.updateControlMode

- Kind: method
- Signature: (self, mode, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mode", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin.updateSettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/shared/minimap/common.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_StepRepairPointEntriesPlugin__addRPEntry", 
    "_StepRepairPointEntriesPlugin__onCircleStatusChanged", 
    "_StepRepairPointEntriesPlugin__onStepRepairPointActiveStateChanged", 
    "_StepRepairPointEntriesPlugin__onStepRepairPointAdded", 
    "_StepRepairPointEntriesPlugin__ptDict", 
    "fini", 
    "start"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin._StepRepairPointEntriesPlugin__addRPEntry

- Kind: method
- Signature: (self, symbol, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "symbol", 
      "position"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 849, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin._StepRepairPointEntriesPlugin__onCircleStatusChanged

- Kind: method
- Signature: (self, type_, pointId, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "type_", 
      "pointId", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 828, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin._StepRepairPointEntriesPlugin__onStepRepairPointActiveStateChanged

- Kind: method
- Signature: (self, pointId, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pointId", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 843, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin._StepRepairPointEntriesPlugin__onStepRepairPointAdded

- Kind: method
- Signature: (self, stepRepairPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepRepairPoint"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 836, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 797, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "BROADCAST_BATTLE_MESSAGE", 
    "BROADCAST_UNIT_MESSAGE", 
    "CUSTOM_ACTION_ID", 
    "DEINIT_BATTLE_CHAT", 
    "DEINIT_UNIT_CHAT", 
    "ENTER_VOIP_CHANNEL", 
    "FIND_USERS_BY_NAME", 
    "GET_VOIP_CREDENTIALS", 
    "INIT_BATTLE_CHAT", 
    "INIT_UNIT_CHAT", 
    "LEAVE_VOIP_CHANNEL", 
    "LOG_VIVOX_LOGIN", 
    "ON_BATTLE_MESSAGE_BROADCAST", 
    "ON_UNIT_MESSAGE_BROADCAST", 
    "REINIT_BATTLE_CHAT", 
    "RESPONSE_FAILURE", 
    "RESPONSE_SUCCESS", 
    "_ADMIN_COMMAND_START_ID", 
    "_BATTLE_ACTION_END_ID", 
    "_BATTLE_ACTION_START_ID", 
    "_BATTLE_CHAT_COMMAND_START_ID", 
    "_UNIT_ACTION_END_ID", 
    "_UNIT_ACTION_START_ID", 
    "_UNIT_COMMAND_START_ID", 
    "adminChatCommandFromActionID", 
    "battleChatCommandFromActionID", 
    "getActionName", 
    "isBattleChatAction", 
    "isChatActionSusceptibleToBan", 
    "isRateLimitedBroadcastFromClient", 
    "isUnitChatAction", 
    "unitChatCommandFromActionID"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS.adminChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS.battleChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS.getActionName

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS.isBattleChatAction

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS.isChatActionSusceptibleToBan

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS.isRateLimitedBroadcastFromClient

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS.isUnitChatAction

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS.unitChatCommandFromActionID

- Kind: method
- Signature: (actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/messenger_common_chat2.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap._C_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ALIVE_VEHICLES", 
    "DEAD_VEHICLES", 
    "EQUIPMENTS", 
    "FLAGS", 
    "HQS", 
    "ICONS", 
    "PERSONAL", 
    "PROTECTION_ZONE", 
    "TEAM_POINTS", 
    "ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap._DOWN_SCALE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._EMinimapMouseKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "KEY_MBL", 
    "KEY_MBM", 
    "KEY_MBR", 
    "KEY_M_1", 
    "KEY_M_2", 
    "KEY_M_3", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap._EPIC_BASE_PING_RANGE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._EPIC_HQS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._EPIC_ICONS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._EPIC_PROTECTION_ZONE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._EPIC_TEAM_POINTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._EPIC_ZONES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._FRONT_LINE_DEV_VISUALIZATION_SUPPORTED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._IS_COORDINATOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._LOCATION_PING_RANGE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._MAX_BASE_SCALE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._METERS_IN_1X_ZOOM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._MINI_MINIMAP_HIGHLIGHT_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._MINI_MINIMAP_SIZE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._MIN_BASE_SCALE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._MIN_RANGE_SCALE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._RESPAWN_VISUALIZATION_ENTRY_1

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._RESPAWN_VISUALIZATION_ENTRY_2

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._RESPAWN_VISUALIZATION_ENTRY_3

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._S_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "ALLY_TEAM_BASE", 
    "ALLY_TEAM_SPAWN", 
    "ANIMATION", 
    "AOE_ARTILLERY_ENTRY", 
    "ARCADE_CAMERA", 
    "ARTILLERY_ENTRY", 
    "ARTILLERY_YELLOW_ENTRY", 
    "ARTY_HIT_DOT_MARKER", 
    "ARTY_MARKER", 
    "ATTENTION_MARKER", 
    "BOMBER_ENTRY", 
    "COMP7_RECON", 
    "CONTROL_POINT", 
    "DEAD_POINT", 
    "DISCOVERED_ITEM_MARKER", 
    "ENEMY_TEAM_BASE", 
    "ENEMY_TEAM_SPAWN", 
    "EPIC_DEPLOY_HQ_ALLY", 
    "EPIC_DEPLOY_HQ_ENEMY", 
    "EPIC_DEPLOY_SECTOR_BASE_ALLY", 
    "EPIC_DEPLOY_SECTOR_BASE_ENEMY", 
    "EPIC_FLP", 
    "EPIC_HQ", 
    "EPIC_HQ_ALLY", 
    "EPIC_HQ_ENEMY", 
    "EPIC_PROTECTION_ZONE", 
    "EPIC_REPAIR", 
    "EPIC_SECTOR", 
    "EPIC_SECTOR_ALLY_BASE", 
    "EPIC_SECTOR_ENEMY_BASE", 
    "EPIC_SECTOR_OVERLAY", 
    "FLAG_POINT_MARKER", 
    "LOCATION_MARKER", 
    "MARK_OBJECTIVE_ATK", 
    "MARK_OBJECTIVE_DEF", 
    "MARK_OBJECTIVE_REPLY_ATK", 
    "MARK_OBJECTIVE_REPLY_DEF", 
    "MARK_POSITION", 
    "NAVIGATION_POINT_MARKER", 
    "RADAR_ANIM", 
    "RECON_ENTRY", 
    "SHOOTING_POINT_MARKER", 
    "SIGHT_POINTER", 
    "SMOKE_ENTRY", 
    "STRATEGIC_CAMERA", 
    "UNSPOTTED_MARKER", 
    "VEHICLE", 
    "VIDEO_CAMERA", 
    "VIEW_POINT", 
    "VIEW_RANGE_CIRCLES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.battle.epic.minimap._UP_SCALE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._ZOOM_MODE_MIN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._ZOOM_MODE_STEP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._ZOOM_MULTIPLIER_TEXT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.epic.minimap._logger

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

### gui.Scaleform.daapi.view.battle.epic.minimap.decimal_round

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "number", 
      "precision", 
      "rounding"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      "ROUND_HALF_UP"
    ], 
    "filename": "scripts/common/math_common.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.getScaleformKey

- Kind: function
- Signature: (bigworldKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bigworldKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/key_mapping.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.makeMousePositionToEpicWorldPosition

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "clickedX", 
      "clickedY", 
      "bounds", 
      "hitArea"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "210"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/battle/epic/minimap.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.old_div

- Kind: function
- Signature: (a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "a", 
      "b"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/past/utils/__init__.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.battle.epic.minimap.viewvalues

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

- gui.Scaleform.daapi.view.battle.epic.minimap.AAD — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AAD._AXIS_ALIGNED_DIRECTION__getBoundingBoxSegmentByDirectionInternal (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AAD — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AAD.getBoundingBoxSegmentByDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AAD — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AAD.getBoundingBoxSegmentByDirection3D (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AAD — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AAD.toVector (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__addEntryToPool (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__clearAoIToFarCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__clearDestroyCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__getSpottedAnimation (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__handleAoIToFarCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__handleDestroyCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__handleShowExtendedInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__onMinimapVehicleAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__onMinimapVehicleRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__onTeamChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__playSpottedSound (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setAlive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setAoIToFarCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setDestroyCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setDestroyed (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setGUILabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__setLocationAndMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__showFeatures (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__showMinimapHP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__showVehicleHp (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._ArenaVehiclesPlugin__switchToVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._convertSettingToFeatures (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._getDisplayedName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._getDisplayedVehicleClassTag (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._getGuiPropsName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._getIsObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._getPlayerVehicleID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._getSymbolName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._hideVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._notifyVehicleAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._notifyVehicleRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._onMinimapFeedbackReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._onVehicleFeedbackReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._onVehicleHealthChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._setInAoI (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._setVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._showVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin._skipMarker (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.addVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.getVehiclePosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.invalidateArenaInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.invalidatePlayerStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.invalidateVehicleStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.invalidateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.setShowMinimapHP (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.updateControlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.updatePositions (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.updateSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin.updateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.ArenaVehiclesPlugin — INHERITS → gui.battle_control.arena_info.interfaces.IVehiclesAndPositionsController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.BATTLE_CHAT_COMMAND_NAMES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.BATTLE_MINIMAP_CONSTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.CONTROLS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.CTRL_MODE_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.CenteredPersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.CenteredPersonalEntriesPlugin._CenteredPersonalEntriesPlugin__centerMapBasedOnMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.CenteredPersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.CenteredPersonalEntriesPlugin._getPostmortemCenterEntry (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.CenteredPersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.CenteredPersonalEntriesPlugin.initControlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.CenteredPersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.CenteredPersonalEntriesPlugin.updateControlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.CenteredPersonalEntriesPlugin — INHERITS → gui.Scaleform.daapi.view.battle.epic.minimap.RespawningPersonalEntriesPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.DevelopmentRespawnEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.DevelopmentRespawnEntriesPlugin._DevelopmentRespawnEntriesPlugin__addRPEntry (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.DevelopmentRespawnEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.DevelopmentRespawnEntriesPlugin._DevelopmentRespawnEntriesPlugin__onFrontLineInfoUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.DevelopmentRespawnEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.DevelopmentRespawnEntriesPlugin.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.DevelopmentRespawnEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.DevelopmentRespawnEntriesPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.DevelopmentRespawnEntriesPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.EPIC_BATTLE_TEAM_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicGlobalSettingsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.EpicGlobalSettingsPlugin._toogleVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicGlobalSettingsPlugin — INHERITS → gui.Scaleform.daapi.view.battle.classic.minimap.GlobalSettingsPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent._EpicMinimapComponent__calculateRangeScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent._EpicMinimapComponent__onSettingsApplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent._EpicMinimapComponent__updateMapShortcutLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent._EpicMinimapComponent__zoomText (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent._createFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent._getMaxZoomMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent._processMinimapSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent._setupPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent.changeMinimapZoom (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent.getCenterPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent.getPositionOfEntry (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent.getRangeScale (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent.getVisualBounds (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent.getZoomMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent.onZoomModeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent.setEntryParameters (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent.setMinimapCenterEntry (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent.updateSectorStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent.updateZoomMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapComponent — INHERITS → gui.Scaleform.daapi.view.meta.EpicMinimapMeta.EpicMinimapMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapMeta.as_setMapDimensionsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapMeta.as_setMapShortcutKeyCodeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapMeta.as_setZoomModeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapMeta.as_updateSectorStateStatsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapMeta.onZoomModeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapMeta — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.component.MinimapComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin._EpicMinimapPingPlugin__getNearestBaseForPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin._EpicMinimapPingPlugin__getNearestHQForPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin._EpicMinimapPingPlugin__make3DPingHQ (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin._EpicMinimapPingPlugin__onSectorBaseAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin._getClickPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin._getIdByBaseNumber (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin._onPlayerMissionUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin._processCommandByPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.plugins.MinimapPingPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicTeleportPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.EpicTeleportPlugin.onMinimapClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.EpicTeleportPlugin — INHERITS → gui.Scaleform.daapi.view.battle.epic.minimap.EpicMinimapPingPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.FEEDBACK_EVENT_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin._GlobalSettingsPlugin__handleKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin._GlobalSettingsPlugin__handleMinimapCmd (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin._GlobalSettingsPlugin__handleRepeatKeyEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin._GlobalSettingsPlugin__setSizeByStep (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin._GlobalSettingsPlugin__updateAlpha (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin._changeSizeSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin._saveSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin._toogleVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin.applyNewSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin.updateSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.GlobalSettingsPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__addHQEntry (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__onActionAddedToMarkerReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__onDestructibleEntityAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__onDestructibleEntityHealthChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__onMinimapFeedbackReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__onRemoveCommandReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin._HeadquartersStatusEntriesPlugin__onReplyFeedbackReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.HeadquartersStatusEntriesPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore — DECLARES_PROPERTY → gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.battle.epic.minimap.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.LAYER_NAMES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.MINIMAP_SCALE_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.MarkerType — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.MarkerType.getEnumValueByName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.MarkerType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.PROGRESS_CIRCLE_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__addDrawRangeCircle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__addMaxViewRangeCircle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__addMinSpottingRangeCircle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__addViewRangeCircle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__clearYawLimit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__createCameraEntries (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__hideDirectionLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__onKillerVisionEnter (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__onKillerVisionExit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__onMinimapFeedbackReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__onPostMortemSwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__onRespawnBaseMoving (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__removeAllCircles (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__removeDrawRangeCircle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__removeMaxViewRangeCircle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__removeMinSpottingRangeCircle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__removeViewRangeCircle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__setupYawLimit (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__showDirectionLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__updateCameraEntries (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__updateViewPointEntry (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._PersonalEntriesPlugin__updateViewRangeCircle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._calcCircularVisionRadius (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._canShowDirectionLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._canShowDrawRangeCircle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._canShowMaxViewRangeCircle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._canShowMinSpottingRangeCircle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._canShowViewRangeCircle (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._enableCameraEntryInCtrlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._getAnimationID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._getCameraIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._getDeadPointID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._getIsObserver (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._getPlayerVehicleID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._getSelectedCameraID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._getViewPointID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._getViewRangeCirclesID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._getViewRangeRadius (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._hideMarkup (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._invalidateMarkup (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._isAlive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._onVehicleFeedbackReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._onVehicleStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._updateCirlcesState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._updateDeadPointEntry (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._updateDirectionLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin._updateYawLimits (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin.clearCamera (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin.initControlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin.setDefaultViewRangeCircleSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin.updateControlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin.updateSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin.updateVehiclesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.PersonalEntriesPlugin — INHERITS → gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.ProtectionZoneEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ProtectionZoneEntriesPlugin._ProtectionZoneEntriesPlugin__addProtectionZoneEntry (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ProtectionZoneEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ProtectionZoneEntriesPlugin._ProtectionZoneEntriesPlugin__onProtZoneAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ProtectionZoneEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ProtectionZoneEntriesPlugin.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ProtectionZoneEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.ProtectionZoneEntriesPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.ProtectionZoneEntriesPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.RecoveringVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.RecoveringVehiclesPlugin._RecoveringVehiclesPlugin__arena_onVehicleRecovered (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.RecoveringVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.RecoveringVehiclesPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.RecoveringVehiclesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.RecoveringVehiclesPlugin.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.RecoveringVehiclesPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.plugins.ArenaVehiclesPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.ReplyState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.RespawningPersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.RespawningPersonalEntriesPlugin._enableCameraEntryInCtrlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.RespawningPersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.RespawningPersonalEntriesPlugin._invalidateMarkup (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.RespawningPersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.RespawningPersonalEntriesPlugin._updateCirlcesState (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.RespawningPersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.RespawningPersonalEntriesPlugin.initControlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.RespawningPersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.RespawningPersonalEntriesPlugin.updateControlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.RespawningPersonalEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.RespawningPersonalEntriesPlugin.updateSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.RespawningPersonalEntriesPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.plugins.PersonalEntriesPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__addPointEntry (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__onActionAddedToObjectiveMarkerReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__onRemoveCommandReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__onReplyFeedbackReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__onSectorBaseAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__onSectorBaseCaptured (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin._SectorBaseEntriesPlugin__onSectorBasePointsUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SectorBaseEntriesPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.common.EntriesPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.SectorOverlayEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.SectorOverlayEntriesPlugin._SectorOverlayEntriesPlugin__onOverlayTriggered (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SectorOverlayEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.SectorOverlayEntriesPlugin._SectorOverlayEntriesPlugin__onRespawnVisibility (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SectorOverlayEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.SectorOverlayEntriesPlugin._onPlayerSectorGroupChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SectorOverlayEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.SectorOverlayEntriesPlugin.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SectorOverlayEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.SectorOverlayEntriesPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SectorOverlayEntriesPlugin — INHERITS → gui.Scaleform.daapi.view.battle.epic.minimap.SectorStatusEntriesPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.SectorStatusEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.SectorStatusEntriesPlugin._SectorStatusEntriesPlugin__addZoneEntry (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SectorStatusEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.SectorStatusEntriesPlugin._SectorStatusEntriesPlugin__onSectorGroupUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SectorStatusEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.SectorStatusEntriesPlugin._onPlayerSectorGroupChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SectorStatusEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.SectorStatusEntriesPlugin.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SectorStatusEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.SectorStatusEntriesPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SectorStatusEntriesPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._addEntry (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._delEntry (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._invoke (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._isInArcadeMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._isInArtyMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._isInFreeCamMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._isInPostmortemMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._isInRespawnDeath (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._isInStrategicMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._isInVideoMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._isVehicleSelection (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._move (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._playSound2D (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._setActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin._setMatrix (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin.applyNewSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin.initControlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin.onMinimapClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin.updateControlMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin.updateSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.SimplePlugin — INHERITS → gui.shared.utils.plugins.IPlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin._StepRepairPointEntriesPlugin__addRPEntry (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin._StepRepairPointEntriesPlugin__onCircleStatusChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin._StepRepairPointEntriesPlugin__onStepRepairPointActiveStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin._StepRepairPointEntriesPlugin__onStepRepairPointAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap.StepRepairPointEntriesPlugin — INHERITS → gui.Scaleform.daapi.view.battle.shared.minimap.common.SimplePlugin (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS.adminChatCommandFromActionID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS.battleChatCommandFromActionID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS.getActionName (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS.isBattleChatAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS.isChatActionSusceptibleToBan (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS.isRateLimitedBroadcastFromClient (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS.isUnitChatAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS — DECLARES_METHOD → gui.Scaleform.daapi.view.battle.epic.minimap._ACTIONS.unitChatCommandFromActionID (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.epic.minimap._C_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap._EMinimapMouseKey — INHERITS → enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap._S_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.epic.minimap — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.battle.epic.minimap — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.epic.minimap — IMPORTS → CommandMapping (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.epic.minimap — IMPORTS → GUI (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.epic.minimap — IMPORTS → Math (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.epic.minimap — IMPORTS → gui.Scaleform.daapi.view.battle.shared.minimap.common (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.epic.minimap — IMPORTS → gui.Scaleform.daapi.view.battle.shared.minimap.plugins (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.epic.minimap — IMPORTS → gui.Scaleform.daapi.view.battle.shared.minimap.settings (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.epic.minimap — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.epic.minimap — IMPORTS → gui.battle_control.minimap_utils (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.epic.minimap — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.epic.minimap — IMPORTS → logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.epic.minimap — IMPORTS → os (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:28:38Z | runtime_introspection | Read-only REPL inventory: 396 symbols and 377 relationships.
