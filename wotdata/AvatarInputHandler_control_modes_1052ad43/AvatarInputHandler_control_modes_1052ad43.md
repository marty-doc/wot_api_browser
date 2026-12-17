# AvatarInputHandler.control_modes runtime API

- Module: AvatarInputHandler.control_modes
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:58Z
- Symbols: 624
- Resources: 0

## Runtime symbols

### AvatarInputHandler.control_modes

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 102, 
  "attribute_names": [
    "AIMING_MODE", 
    "AccountSettings", 
    "AimingSystems", 
    "ArcadeCamera", 
    "ArcadeControlMode", 
    "ArtyCamera", 
    "ArtyControlMode", 
    "BattleReplay", 
    "BigWorld", 
    "CTRL_MODES", 
    "CTRL_MODE_NAME", 
    "CallbackDelayer", 
    "CameraLocationPoint", 
    "CommandMapping", 
    "DeathFreeCamMode", 
    "DebugControlMode", 
    "DualGunCamera", 
    "DualGunControlMode", 
    "ENTITY_IN_FOCUS_TYPE", 
    "EVENT_BUS_SCOPE", 
    "EmptyControlMode", 
    "Enum", 
    "FEEDBACK_EVENT_ID", 
    "FREE_CAM_USES_COUNT", 
    "FreeVideoCamera", 
    "GUI", 
    "GUI_SETTINGS", 
    "GUN_MARKER_FLAG", 
    "IBattleSessionProvider", 
    "IControlMode", 
    "ISettingsCore", 
    "Keys", 
    "LAST_ARTY_CTRL_MODE", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "MagneticAimSettings", 
    "Math", 
    "MultiGunGunControlMode", 
    "POSTMORTEM_MODIFIERS", 
    "PostMortemControlMode", 
    "PostmortemDelay", 
    "PrebattleHighlightsCamera", 
    "PrebattleHighlightsControlMode", 
    "ResMgr", 
    "SPECTATOR_MODE", 
    "SPGAim", 
    "SPGAimEntranceModeOptions", 
    "STRATEGIC_CAMERA", 
    "SniperCamera", 
    "SniperControlMode", 
    "SoundGroups", 
    "StrategicCamera", 
    "StrategicCamerasInterpolator", 
    "StrategicControlMode", 
    "SwitchToPlaces", 
    "TRIGGER_TYPE", 
    "TriggersManager", 
    "TwinGunControlMode", 
    "VEHICLE_SIEGE_STATE", 
    "Vehicle", 
    "VideoCamera", 
    "VideoCameraControlMode", 
    "_DEFAULT_SPEED_LEVEL_LIMITS", 
    "_GunControlMode", 
    "_MouseVehicleRotator", 
    "_PostmortemSwitchType", 
    "_TrajectoryControlMode", 
    "_buildTexCoord", 
    "_isEnabledChangeModeByScroll", 
    "_logger", 
    "_readCameraTransitionSettings", 
    "_setCameraFluency", 
    "_sign", 
    "_swap", 
    "_xml", 
    "absolute_import", 
    "aih_global_binding", 
    "avatar_getter", 
    "cameras", 
    "collideDynamicAndStatic", 
    "constants", 
    "dependency", 
    "division", 
    "events", 
    "findFirst", 
    "g_eventBus", 
    "g_repeatKeyHandlers", 
    "getFocalPoint", 
    "getSPGShotFlyTime", 
    "getSPGShotResult", 
    "getShotTargetInfo", 
    "gun_marker_ctrl", 
    "logging", 
    "magneticAimProcessor", 
    "math_utils", 
    "namedtuple", 
    "partial", 
    "time", 
    "twin_gun_camera", 
    "uniprof", 
    "vehicle_getter", 
    "weakref"
  ]
}

### AvatarInputHandler.control_modes.AIMING_MODE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "SHOOTING", 
    "TARGET_LOCK", 
    "USER_DISABLED"
  ], 
  "bases": []
}

### AvatarInputHandler.control_modes.AccountSettings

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

### AvatarInputHandler.control_modes.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.AccountSettings", 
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

### AvatarInputHandler.control_modes.ArcadeControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_ArcadeControlMode__activateAlternateMode", 
    "_ArcadeControlMode__getSpgAlternativeMode", 
    "_ArcadeControlMode__multiGunCollisions", 
    "_ArcadeControlMode__settingsCore", 
    "_setupCamera", 
    "alwaysReceiveKeyEvents", 
    "create", 
    "destroy", 
    "enable", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "onChangeControlModeByScroll", 
    "onMinimapClicked", 
    "postmortemCamParams", 
    "setForcedGuiControlMode", 
    "updateTargetedEnemiesForGuns"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes._GunControlMode"
  ]
}

### AvatarInputHandler.control_modes.ArcadeControlMode._ArcadeControlMode__activateAlternateMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.ArcadeControlMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pos", 
      "bByScroll"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 769, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.ArcadeControlMode._ArcadeControlMode__getSpgAlternativeMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.ArcadeControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 846, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.ArcadeControlMode._setupCamera

- Kind: method
- Signature: (self, dataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.ArcadeControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.ArcadeControlMode.alwaysReceiveKeyEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.ArcadeControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDown"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.ArcadeControlMode.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.ArcadeControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 584, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.ArcadeControlMode.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.ArcadeControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.ArcadeControlMode.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.ArcadeControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### AvatarInputHandler.control_modes.ArcadeControlMode.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.ArcadeControlMode", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 630, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.ArcadeControlMode.handleMouseEvent

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.ArcadeControlMode", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dx", 
      "dy", 
      "dz"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.ArcadeControlMode.onChangeControlModeByScroll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.ArcadeControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.ArcadeControlMode.onMinimapClicked

- Kind: method
- Signature: (self, worldPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.ArcadeControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "worldPos"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 731, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.ArcadeControlMode.postmortemCamParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.ArcadeControlMode"
}

### AvatarInputHandler.control_modes.ArcadeControlMode.setForcedGuiControlMode

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.ArcadeControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.ArcadeControlMode.updateTargetedEnemiesForGuns

- Kind: method
- Signature: (self, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.ArcadeControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collisions"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.ArtyControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_TRAJECTORY_UPDATE_INTERVAL", 
    "disable", 
    "enable"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes._TrajectoryControlMode"
  ]
}

### AvatarInputHandler.control_modes.ArtyControlMode.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.ArtyControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.ArtyControlMode.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.ArtyControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### AvatarInputHandler.control_modes.CTRL_MODE_NAME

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

### AvatarInputHandler.control_modes.CallbackDelayer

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

### AvatarInputHandler.control_modes.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.CallbackDelayer", 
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

### AvatarInputHandler.control_modes.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.CallbackDelayer", 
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

### AvatarInputHandler.control_modes.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.CallbackDelayer", 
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

### AvatarInputHandler.control_modes.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.CallbackDelayer", 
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

### AvatarInputHandler.control_modes.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.CallbackDelayer", 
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

### AvatarInputHandler.control_modes.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.CallbackDelayer", 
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

### AvatarInputHandler.control_modes.CameraLocationPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "keyForSortLocationPoint"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.control_modes.CameraLocationPoint.keyForSortLocationPoint

- Kind: method
- Signature: (point)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.CameraLocationPoint", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "point"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.DeathFreeCamMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_DeathFreeCamMode__changeVehicle", 
    "_DeathFreeCamMode__getAliveAllies", 
    "_DeathFreeCamMode__onMarkersManagerMarkersCreated", 
    "_DeathFreeCamMode__onRespawnInfoUpdated", 
    "_DeathFreeCamMode__onVehicleFeedbackReceived", 
    "_createCamera", 
    "_raycastToTarget", 
    "alwaysReceiveKeyEvents", 
    "canObserveVehicle", 
    "destroy", 
    "disable", 
    "enable", 
    "getVehicleFollowTarget", 
    "guiSessionProvider", 
    "handleKeyEvent", 
    "isAttachedOnVehicle", 
    "isSelfVehicle", 
    "markersManager", 
    "onSwitchViewpoint", 
    "overridePose", 
    "selectPlayer", 
    "setForcedGuiControlMode", 
    "showFreeCamHints"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes.VideoCameraControlMode", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### AvatarInputHandler.control_modes.DeathFreeCamMode._DeathFreeCamMode__changeVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.DeathFreeCamMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "transitionTime"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2999, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.DeathFreeCamMode._DeathFreeCamMode__getAliveAllies

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.DeathFreeCamMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2986, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.DeathFreeCamMode._DeathFreeCamMode__onMarkersManagerMarkersCreated

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.DeathFreeCamMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2769, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.DeathFreeCamMode._DeathFreeCamMode__onRespawnInfoUpdated

- Kind: method
- Signature: (self, respawnInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.DeathFreeCamMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "respawnInfo"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 3023, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.DeathFreeCamMode._DeathFreeCamMode__onVehicleFeedbackReceived

- Kind: method
- Signature: (self, eventID, vehicleID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.DeathFreeCamMode", 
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
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2977, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.DeathFreeCamMode._createCamera

- Kind: method
- Signature: (self, cameraDataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.DeathFreeCamMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cameraDataSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2974, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.DeathFreeCamMode._raycastToTarget

- Kind: method
- Signature: (self, targetID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.DeathFreeCamMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2965, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.DeathFreeCamMode.alwaysReceiveKeyEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.DeathFreeCamMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDown"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2932, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.DeathFreeCamMode.canObserveVehicle

- Kind: method
- Signature: (player, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.DeathFreeCamMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "player", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2826, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.DeathFreeCamMode.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.DeathFreeCamMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2762, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.DeathFreeCamMode.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.DeathFreeCamMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2878, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.DeathFreeCamMode.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.DeathFreeCamMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2848, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### AvatarInputHandler.control_modes.DeathFreeCamMode.getVehicleFollowTarget

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.DeathFreeCamMode", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2775, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.DeathFreeCamMode.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.DeathFreeCamMode", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2890, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.DeathFreeCamMode.isAttachedOnVehicle

- Kind: method
- Signature: (vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.DeathFreeCamMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2816, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.DeathFreeCamMode.isSelfVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.DeathFreeCamMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2951, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.DeathFreeCamMode.onSwitchViewpoint

- Kind: method
- Signature: (self, vehicleID, cameraPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.DeathFreeCamMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "cameraPos"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2954, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.DeathFreeCamMode.overridePose

- Kind: method
- Signature: (self, pos, rot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.DeathFreeCamMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pos", 
      "rot"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2944, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.DeathFreeCamMode.selectPlayer

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.DeathFreeCamMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.DeathFreeCamMode.setForcedGuiControlMode

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.DeathFreeCamMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2939, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.DeathFreeCamMode.showFreeCamHints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.DeathFreeCamMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2962, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.DebugControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "camera", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "getCameraPosition", 
    "getEnabled", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "isManualBind", 
    "isSelfVehicle", 
    "setCameraPosition", 
    "setForcedGuiControlMode"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes.IControlMode"
  ]
}

### AvatarInputHandler.control_modes.DebugControlMode.camera

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.DebugControlMode"
}

### AvatarInputHandler.control_modes.DebugControlMode.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.DebugControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 466, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.DebugControlMode.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.DebugControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.DebugControlMode.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.DebugControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.DebugControlMode.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.DebugControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 480, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### AvatarInputHandler.control_modes.DebugControlMode.getCameraPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.DebugControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.DebugControlMode.getEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.DebugControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 521, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.DebugControlMode.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.DebugControlMode", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.DebugControlMode.handleMouseEvent

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.DebugControlMode", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dx", 
      "dy", 
      "dz"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 516, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.DebugControlMode.isManualBind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.DebugControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 532, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.DebugControlMode.isSelfVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.DebugControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.DebugControlMode.setCameraPosition

- Kind: method
- Signature: (self, x, y, z)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.DebugControlMode", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "z"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 524, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.DebugControlMode.setForcedGuiControlMode

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.DebugControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 492, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.DualGunControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_CAMERA_CLS", 
    "_onActiveGunsChanged", 
    "alwaysReceiveKeyEvents", 
    "handleKeyEvent", 
    "setForcedGuiControlMode"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes.MultiGunGunControlMode"
  ]
}

### AvatarInputHandler.control_modes.DualGunControlMode._onActiveGunsChanged

- Kind: method
- Signature: (self, activeGuns, switchDelay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.DualGunControlMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "activeGuns", 
      "switchDelay"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1677, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.DualGunControlMode.alwaysReceiveKeyEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.DualGunControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDown"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1661, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.DualGunControlMode.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.DualGunControlMode", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1668, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.DualGunControlMode.setForcedGuiControlMode

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.DualGunControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.ENTITY_IN_FOCUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "DESTRUCTIBLE_ENTITY", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.control_modes.EVENT_BUS_SCOPE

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

### AvatarInputHandler.control_modes.EmptyControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "AvatarInputHandler.control_modes.IControlMode"
  ]
}

### AvatarInputHandler.control_modes.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.control_modes.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.FEEDBACK_EVENT_ID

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

### AvatarInputHandler.control_modes.FREE_CAM_USES_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### AvatarInputHandler.control_modes.FreeVideoCamera

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "_FreeVideoCamera__getSideCollisions", 
    "_FreeVideoCamera__handleAdvancedCollision", 
    "_FreeVideoCamera__initMovementSensors", 
    "_FreeVideoCamera__onMappingChanged", 
    "_FreeVideoCamera__raycastTo", 
    "_FreeVideoCamera__readCollisionSettings", 
    "_FreeVideoCamera__updateProperties", 
    "_applyMouseSensitivityFromAccount", 
    "_checkSpaceBounds", 
    "_getConfigsKey", 
    "_getMouseSensitivitySettingKey", 
    "_handleCollision", 
    "_isKeyPressed", 
    "_makeCfg", 
    "_readBaseCfg", 
    "_readCfg", 
    "_readConfigs", 
    "_readMovementSettings", 
    "_readRotationSettings", 
    "_readUserCfg", 
    "_update", 
    "aimingSystem", 
    "camera", 
    "destroy", 
    "disable", 
    "enable", 
    "getAlignerToLandClass", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "reload", 
    "setHeight", 
    "setMinMaxHeight", 
    "setUserConfigValue", 
    "writeUserPreferences"
  ], 
  "bases": [
    "AvatarInputHandler.VideoCamera.VideoCamera", 
    "AvatarInputHandler.DynamicCameras.CameraWithSettings"
  ]
}

### AvatarInputHandler.control_modes.FreeVideoCamera._FreeVideoCamera__getSideCollisions

- Kind: method
- Signature: (self, lookPoint, pos, rightVector, raycastSideOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "lookPoint", 
      "pos", 
      "rightVector", 
      "raycastSideOffset"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/free_camera.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.FreeVideoCamera._FreeVideoCamera__handleAdvancedCollision

- Kind: method
- Signature: (self, pos, lookDir, vel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "pos", 
      "lookDir", 
      "vel"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/free_camera.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.FreeVideoCamera._FreeVideoCamera__initMovementSensors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/free_camera.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.FreeVideoCamera._FreeVideoCamera__onMappingChanged

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/free_camera.py", 
    "first_line": 501, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.FreeVideoCamera._FreeVideoCamera__raycastTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "end", 
      "skipFlags", 
      "ignoreDynamicId", 
      "ignorePart"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      "0", 
      "-1"
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/free_camera.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.FreeVideoCamera._FreeVideoCamera__readCollisionSettings

- Kind: method
- Signature: (self, configDataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "configDataSec"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/free_camera.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.FreeVideoCamera._FreeVideoCamera__updateProperties

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/free_camera.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.FreeVideoCamera._applyMouseSensitivityFromAccount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/free_camera.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.FreeVideoCamera._checkSpaceBounds

- Kind: method
- Signature: (self, startPos, endPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "startPos", 
      "endPos"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/free_camera.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.FreeVideoCamera._getConfigsKey

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/free_camera.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.FreeVideoCamera._getMouseSensitivitySettingKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/free_camera.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.FreeVideoCamera._handleCollision

- Kind: method
- Signature: (self, vel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vel"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/free_camera.py", 
    "first_line": 340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.FreeVideoCamera._isKeyPressed

- Kind: method
- Signature: (self, mapping, defaultKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mapping", 
      "defaultKey"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/free_camera.py", 
    "first_line": 335, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.FreeVideoCamera._makeCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/free_camera.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.FreeVideoCamera._readBaseCfg

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataSec"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/free_camera.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.FreeVideoCamera._readCfg

- Kind: method
- Signature: (self, configDataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "configDataSec"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/free_camera.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.FreeVideoCamera._readConfigs

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataSec"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/free_camera.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.FreeVideoCamera._readMovementSettings

- Kind: method
- Signature: (self, configDataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "configDataSec"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/free_camera.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.FreeVideoCamera._readRotationSettings

- Kind: method
- Signature: (self, configDataSec, rotationMappings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "configDataSec", 
      "rotationMappings"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/free_camera.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.FreeVideoCamera._readUserCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/free_camera.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.FreeVideoCamera._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/free_camera.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.FreeVideoCamera.aimingSystem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera"
}

### AvatarInputHandler.control_modes.FreeVideoCamera.camera

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera"
}

### AvatarInputHandler.control_modes.FreeVideoCamera.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/free_camera.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.FreeVideoCamera.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/free_camera.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.FreeVideoCamera.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/free_camera.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### AvatarInputHandler.control_modes.FreeVideoCamera.getAlignerToLandClass

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/free_camera.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.FreeVideoCamera.handleKeyEvent

- Kind: method
- Signature: (self, key, isDown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "isDown"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/free_camera.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.FreeVideoCamera.handleMouseEvent

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dx", 
      "dy", 
      "dz"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/free_camera.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.FreeVideoCamera.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/free_camera.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.FreeVideoCamera.setHeight

- Kind: method
- Signature: (self, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "height"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/free_camera.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.FreeVideoCamera.setMinMaxHeight

- Kind: method
- Signature: (self, minHeight, maxHeight)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "minHeight", 
      "maxHeight"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/free_camera.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.FreeVideoCamera.setUserConfigValue

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/free_camera.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.FreeVideoCamera.writeUserPreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.FreeVideoCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/free_camera.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.GUI_SETTINGS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### AvatarInputHandler.control_modes.GUN_MARKER_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ARTY_HIT_ENABLED", 
    "CLIENT_MODE_ENABLED", 
    "CONTROL_ENABLED", 
    "SERVER_MODE_ENABLED", 
    "UNDEFINED", 
    "VIDEO_MODE_ENABLED"
  ], 
  "bases": [
    "__builtin__.int"
  ]
}

### AvatarInputHandler.control_modes.IBattleSessionProvider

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

### AvatarInputHandler.control_modes.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider", 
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

### AvatarInputHandler.control_modes.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider", 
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

### AvatarInputHandler.control_modes.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider", 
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

### AvatarInputHandler.control_modes.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider"
}

### AvatarInputHandler.control_modes.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider"
}

### AvatarInputHandler.control_modes.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider"
}

### AvatarInputHandler.control_modes.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider", 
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

### AvatarInputHandler.control_modes.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider", 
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

### AvatarInputHandler.control_modes.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider", 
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

### AvatarInputHandler.control_modes.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider", 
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

### AvatarInputHandler.control_modes.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider", 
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

### AvatarInputHandler.control_modes.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider", 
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

### AvatarInputHandler.control_modes.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider", 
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

### AvatarInputHandler.control_modes.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider"
}

### AvatarInputHandler.control_modes.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider"
}

### AvatarInputHandler.control_modes.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider", 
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

### AvatarInputHandler.control_modes.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider", 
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

### AvatarInputHandler.control_modes.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider", 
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

### AvatarInputHandler.control_modes.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider", 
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

### AvatarInputHandler.control_modes.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider", 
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

### AvatarInputHandler.control_modes.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider", 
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

### AvatarInputHandler.control_modes.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider", 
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

### AvatarInputHandler.control_modes.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider", 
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

### AvatarInputHandler.control_modes.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider", 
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

### AvatarInputHandler.control_modes.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider"
}

### AvatarInputHandler.control_modes.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider", 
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

### AvatarInputHandler.control_modes.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider", 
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

### AvatarInputHandler.control_modes.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider", 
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

### AvatarInputHandler.control_modes.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider", 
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

### AvatarInputHandler.control_modes.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider", 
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

### AvatarInputHandler.control_modes.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider", 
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

### AvatarInputHandler.control_modes.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider", 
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

### AvatarInputHandler.control_modes.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider", 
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

### AvatarInputHandler.control_modes.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider", 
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

### AvatarInputHandler.control_modes.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IBattleSessionProvider", 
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

### AvatarInputHandler.control_modes.IControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "alwaysReceiveKeyEvents", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "enableSwitchAutorotationMode", 
    "getAimingMode", 
    "getDesiredShotPoint", 
    "getPreferredAutorotationMode", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "isManualBind", 
    "isSelfVehicle", 
    "onAutorotationChanged", 
    "onMinimapClicked", 
    "onRecreateDevice", 
    "onSwitchViewpoint", 
    "prerequisites", 
    "resetAimingMode", 
    "resetGunMarkers", 
    "selectPlayer", 
    "selectViewPoint", 
    "setAimingMode", 
    "setForcedGuiControlMode", 
    "setGUIVisible", 
    "setGunMarkerFlag", 
    "setObservedVehicle", 
    "updateGunMarker", 
    "updateShootingStatus", 
    "updateTargetedEnemiesForGuns", 
    "updateTrajectory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.control_modes.IControlMode.alwaysReceiveKeyEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDown"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.IControlMode.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.IControlMode.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.IControlMode.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.IControlMode.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### AvatarInputHandler.control_modes.IControlMode.enableSwitchAutorotationMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "triggeredByKey"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.IControlMode.getAimingMode

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mode"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.IControlMode.getDesiredShotPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ignoreAimingMode"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.IControlMode.getPreferredAutorotationMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.IControlMode.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.IControlMode.handleMouseEvent

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dx", 
      "dy", 
      "dz"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.IControlMode.isManualBind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.IControlMode.isSelfVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.IControlMode.onAutorotationChanged

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.IControlMode.onMinimapClicked

- Kind: method
- Signature: (self, worldPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "worldPos"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.IControlMode.onRecreateDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.IControlMode.onSwitchViewpoint

- Kind: method
- Signature: (self, vehicleID, cameraPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "cameraPos"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.IControlMode.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.IControlMode.resetAimingMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.IControlMode.resetGunMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.IControlMode.selectPlayer

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.IControlMode.selectViewPoint

- Kind: method
- Signature: (self, pointID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pointID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.IControlMode.setAimingMode

- Kind: method
- Signature: (self, enable, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enable", 
      "mode"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.IControlMode.setForcedGuiControlMode

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.IControlMode.setGUIVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.IControlMode.setGunMarkerFlag

- Kind: method
- Signature: (self, positive, bit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "positive", 
      "bit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.IControlMode.setObservedVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.IControlMode.updateGunMarker

- Kind: method
- Signature: (self, markerType, gunMarkerInfo, supportMarkersInfo, relaxTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "markerType", 
      "gunMarkerInfo", 
      "supportMarkersInfo", 
      "relaxTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.IControlMode.updateShootingStatus

- Kind: method
- Signature: (self, canShoot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "canShoot"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.IControlMode.updateTargetedEnemiesForGuns

- Kind: method
- Signature: (self, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collisions"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.IControlMode.updateTrajectory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.IControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.ISettingsCore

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

### AvatarInputHandler.control_modes.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.ISettingsCore", 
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

### AvatarInputHandler.control_modes.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.ISettingsCore", 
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

### AvatarInputHandler.control_modes.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.ISettingsCore", 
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

### AvatarInputHandler.control_modes.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.ISettingsCore", 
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

### AvatarInputHandler.control_modes.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.ISettingsCore", 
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

### AvatarInputHandler.control_modes.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.ISettingsCore", 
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

### AvatarInputHandler.control_modes.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.ISettingsCore", 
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

### AvatarInputHandler.control_modes.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.ISettingsCore", 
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

### AvatarInputHandler.control_modes.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.ISettingsCore", 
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

### AvatarInputHandler.control_modes.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.ISettingsCore", 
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

### AvatarInputHandler.control_modes.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.ISettingsCore"
}

### AvatarInputHandler.control_modes.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.ISettingsCore"
}

### AvatarInputHandler.control_modes.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.ISettingsCore", 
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

### AvatarInputHandler.control_modes.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.ISettingsCore"
}

### AvatarInputHandler.control_modes.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.ISettingsCore", 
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

### AvatarInputHandler.control_modes.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.ISettingsCore", 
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

### AvatarInputHandler.control_modes.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.ISettingsCore", 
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

### AvatarInputHandler.control_modes.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.ISettingsCore"
}

### AvatarInputHandler.control_modes.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.ISettingsCore", 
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

### AvatarInputHandler.control_modes.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.ISettingsCore"
}

### AvatarInputHandler.control_modes.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.ISettingsCore", 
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

### AvatarInputHandler.control_modes.LAST_ARTY_CTRL_MODE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### AvatarInputHandler.control_modes.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### AvatarInputHandler.control_modes.MagneticAimSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "KEY_DELAY_SEC", 
    "MAGNETIC_ANGLE", 
    "getMagneticAngle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.control_modes.MagneticAimSettings.getMagneticAngle

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.MagneticAimSettings", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/AimingSystems/magnetic_aim.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.MultiGunGunControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_CAMERA_CLS", 
    "_MultiGunGunControlMode__multiGunCollisions", 
    "_MultiGunGunControlMode__onVehicleFeedbackReceived", 
    "_MultiGunGunControlMode__sessionProvider", 
    "_onActiveGunsChanged", 
    "_setupCamera", 
    "disable", 
    "enable", 
    "updateTargetedEnemiesForGuns"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes.SniperControlMode"
  ]
}

### AvatarInputHandler.control_modes.MultiGunGunControlMode._MultiGunGunControlMode__onVehicleFeedbackReceived

- Kind: method
- Signature: (self, eventID, _, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.MultiGunGunControlMode", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventID", 
      "_", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.MultiGunGunControlMode._onActiveGunsChanged

- Kind: method
- Signature: (self, activeGuns, switchDelay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.MultiGunGunControlMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "activeGuns", 
      "switchDelay"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1637, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.MultiGunGunControlMode._setupCamera

- Kind: method
- Signature: (self, dataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.MultiGunGunControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.MultiGunGunControlMode.disable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.MultiGunGunControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDestroy"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1627, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.MultiGunGunControlMode.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.MultiGunGunControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1621, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### AvatarInputHandler.control_modes.MultiGunGunControlMode.updateTargetedEnemiesForGuns

- Kind: method
- Signature: (self, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.MultiGunGunControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "collisions"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1634, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.POSTMORTEM_MODIFIERS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "DEATHFREECAM", 
    "DISABLE_TANK_CYCLE", 
    "DISABLE_TANK_TARGET_FOLLOW", 
    "ENABLED_IF_NO_ALLY", 
    "FORCED_IF_NO_LIVES", 
    "KILLCAM", 
    "POSTMORTEM"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.control_modes.PostMortemControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "OBSERVE_VEH_DATA", 
    "_IS_POSTMORTEM_DELAY_ENABLED", 
    "_PostMortemControlMode__CAM_FLUENCY", 
    "_PostMortemControlMode__aimOffset", 
    "_PostMortemControlMode__canSwitchVehicle", 
    "_PostMortemControlMode__connectToArena", 
    "_PostMortemControlMode__disconnectFromArena", 
    "_PostMortemControlMode__doPreBind", 
    "_PostMortemControlMode__fakeSwitchToVehicle", 
    "_PostMortemControlMode__finishCameraTransition", 
    "_PostMortemControlMode__getCameraTransitionDuration", 
    "_PostMortemControlMode__getInitialVehicleID", 
    "_PostMortemControlMode__getValidVehicleID", 
    "_PostMortemControlMode__getVehicleMatrix", 
    "_PostMortemControlMode__handleVehicleChange", 
    "_PostMortemControlMode__hasCameraTransitionDuration", 
    "_PostMortemControlMode__isVehicleSwitchFailed", 
    "_PostMortemControlMode__onArenaVehicleKilled", 
    "_PostMortemControlMode__onPeriodChange", 
    "_PostMortemControlMode__onRespawnInfoUpdated", 
    "_PostMortemControlMode__onVehicleFeedbackReceived", 
    "_PostMortemControlMode__onVehicleLeaveWorld", 
    "_PostMortemControlMode__processRespawn", 
    "_PostMortemControlMode__resetSwitchType", 
    "_PostMortemControlMode__setCurrentVehicleID", 
    "_PostMortemControlMode__startPostmortemDelay", 
    "_PostMortemControlMode__switch", 
    "_PostMortemControlMode__switchToVehicle", 
    "_PostMortemControlMode__switchToViewpoint", 
    "_PostMortemControlMode__transitionToCurrentVehicle", 
    "_destroyPostmortemDelay", 
    "_isPostmortemDelayEnabled", 
    "_onMatrixBound", 
    "_onPostmortemDelayStart", 
    "_onPostmortemDelayStop", 
    "_switchToCtrlMode", 
    "aimingMode", 
    "altTargetMode", 
    "camera", 
    "create", 
    "curPostmortemDelay", 
    "curVehicleID", 
    "destroy", 
    "disable", 
    "enable", 
    "getIsPostmortemDelayEnabled", 
    "guiSessionProvider", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "isEnabled", 
    "isSelfVehicle", 
    "onRecreateDevice", 
    "onSwitchViewpoint", 
    "prerequisites", 
    "selectPlayer", 
    "selectViewPoint", 
    "setGUIVisible", 
    "setIsPostmortemDelayEnabled"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes.IControlMode", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__canSwitchVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "checkArcadeCamTransition"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__connectToArena

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2556, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__disconnectFromArena

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2564, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__doPreBind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2464, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__fakeSwitchToVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__finishCameraTransition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__getCameraTransitionDuration

- Kind: method
- Signature: (self, sourceVehicleID, targetVehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "sourceVehicleID", 
      "targetVehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__getInitialVehicleID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "requestedID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__getValidVehicleID

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__getVehicleMatrix

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__handleVehicleChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__hasCameraTransitionDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__isVehicleSwitchFailed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2475, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__onArenaVehicleKilled

- Kind: method
- Signature: (self, targetID, attackerID, equipmentID, reason, numVehiclesAffected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "targetID", 
      "attackerID", 
      "equipmentID", 
      "reason", 
      "numVehiclesAffected"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__onPeriodChange

- Kind: method
- Signature: (self, period, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "period"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2531, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__onRespawnInfoUpdated

- Kind: method
- Signature: (self, respawnInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "respawnInfo"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__onVehicleFeedbackReceived

- Kind: method
- Signature: (self, eventID, vehicleID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode", 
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
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__onVehicleLeaveWorld

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2542, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__processRespawn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__resetSwitchType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__setCurrentVehicleID

- Kind: method
- Signature: (self, newVehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newVehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2488, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__startPostmortemDelay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__switch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isNext"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2419, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__switchToVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetID", 
      "unbind"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2437, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__switchToViewpoint

- Kind: method
- Signature: (self, toId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "toId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__transitionToCurrentVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostMortemControlMode._destroyPostmortemDelay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostMortemControlMode._isPostmortemDelayEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostMortemControlMode._onMatrixBound

- Kind: method
- Signature: (self, isStatic)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isStatic"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostMortemControlMode._onPostmortemDelayStart

- Kind: method
- Signature: (self, killerVehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "killerVehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostMortemControlMode._onPostmortemDelayStop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostMortemControlMode._switchToCtrlMode

- Kind: method
- Signature: (self, targetMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetMode"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostMortemControlMode.aimingMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode"
}

### AvatarInputHandler.control_modes.PostMortemControlMode.altTargetMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode"
}

### AvatarInputHandler.control_modes.PostMortemControlMode.camera

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode"
}

### AvatarInputHandler.control_modes.PostMortemControlMode.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostMortemControlMode.curPostmortemDelay

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode"
}

### AvatarInputHandler.control_modes.PostMortemControlMode.curVehicleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode"
}

### AvatarInputHandler.control_modes.PostMortemControlMode.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1827, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostMortemControlMode.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1961, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostMortemControlMode.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### AvatarInputHandler.control_modes.PostMortemControlMode.getIsPostmortemDelayEnabled

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1737, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostMortemControlMode.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1997, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostMortemControlMode.handleMouseEvent

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dx", 
      "dy", 
      "dz"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2073, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostMortemControlMode.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode"
}

### AvatarInputHandler.control_modes.PostMortemControlMode.isSelfVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostMortemControlMode.onRecreateDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2089, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostMortemControlMode.onSwitchViewpoint

- Kind: method
- Signature: (self, vehicleID, cameraPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "cameraPos"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostMortemControlMode.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1819, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostMortemControlMode.selectPlayer

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2093, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostMortemControlMode.selectViewPoint

- Kind: method
- Signature: (self, pointID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pointID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2097, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostMortemControlMode.setGUIVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostMortemControlMode.setIsPostmortemDelayEnabled

- Kind: method
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostMortemControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1741, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostmortemDelay

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "FADE_DELAY_TIME", 
    "KILLER_VEHICLE_CAMERA_DISTANCE", 
    "KILLER_VEHICLE_CAMERA_PIVOT_SETTINGS", 
    "KILLER_VEHICLE_PITCH_OFFSET", 
    "KILLER_VISION_TIME", 
    "_PostmortemDelay__cancelWait", 
    "_PostmortemDelay__fadeScreen", 
    "_PostmortemDelay__moveCameraTo", 
    "_PostmortemDelay__onContinueBattle", 
    "_PostmortemDelay__onKillerVisionFinished", 
    "_PostmortemDelay__onRoundFinished", 
    "_PostmortemDelay__onVehicleLeaveWorld", 
    "_PostmortemDelay__setCameraSettings", 
    "_PostmortemDelay__showChoiceWindow", 
    "_PostmortemDelay__startKillerVision", 
    "_PostmortemDelay__tryStartKillerVision", 
    "destroy", 
    "handleMouseEvent", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.control_modes.PostmortemDelay._PostmortemDelay__cancelWait

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostmortemDelay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/PostmortemDelay.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostmortemDelay._PostmortemDelay__fadeScreen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostmortemDelay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bFade"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/AvatarInputHandler/PostmortemDelay.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostmortemDelay._PostmortemDelay__moveCameraTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostmortemDelay", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "sourceVehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/PostmortemDelay.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostmortemDelay._PostmortemDelay__onContinueBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostmortemDelay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/PostmortemDelay.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostmortemDelay._PostmortemDelay__onKillerVisionFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostmortemDelay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/PostmortemDelay.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostmortemDelay._PostmortemDelay__onRoundFinished

- Kind: method
- Signature: (self, period, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostmortemDelay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "period"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/PostmortemDelay.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostmortemDelay._PostmortemDelay__onVehicleLeaveWorld

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostmortemDelay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/PostmortemDelay.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostmortemDelay._PostmortemDelay__setCameraSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostmortemDelay", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "targetMP", 
      "pivotSettings", 
      "cameraDistance", 
      "yawPitch"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/PostmortemDelay.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostmortemDelay._PostmortemDelay__showChoiceWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostmortemDelay", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bShow"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/AvatarInputHandler/PostmortemDelay.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostmortemDelay._PostmortemDelay__startKillerVision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostmortemDelay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/PostmortemDelay.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostmortemDelay._PostmortemDelay__tryStartKillerVision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostmortemDelay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/PostmortemDelay.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostmortemDelay.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostmortemDelay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/PostmortemDelay.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostmortemDelay.handleMouseEvent

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostmortemDelay", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dx", 
      "dy", 
      "dz"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/PostmortemDelay.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostmortemDelay.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostmortemDelay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/PostmortemDelay.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PostmortemDelay.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PostmortemDelay", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/PostmortemDelay.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PrebattleHighlightsCamera

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_PrebattleHighlightsCamera__applyCameraSettings", 
    "_PrebattleHighlightsCamera__getPBHCameraGo", 
    "_PrebattleHighlightsCamera__sessionProvider", 
    "_PrebattleHighlightsCamera__subscribeOnSeqEvents", 
    "_PrebattleHighlightsCamera__tryToChangeCamera", 
    "aimingSystem", 
    "disable", 
    "enable"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.control_modes.PrebattleHighlightsCamera._PrebattleHighlightsCamera__applyCameraSettings

- Kind: method
- Signature: (self, go)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PrebattleHighlightsCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "go"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/prebattle_highlights_camera.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PrebattleHighlightsCamera._PrebattleHighlightsCamera__getPBHCameraGo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PrebattleHighlightsCamera", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "size", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/prebattle_highlights_camera.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PrebattleHighlightsCamera._PrebattleHighlightsCamera__subscribeOnSeqEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PrebattleHighlightsCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/prebattle_highlights_camera.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PrebattleHighlightsCamera._PrebattleHighlightsCamera__tryToChangeCamera

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PrebattleHighlightsCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/prebattle_highlights_camera.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PrebattleHighlightsCamera.aimingSystem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.PrebattleHighlightsCamera"
}

### AvatarInputHandler.control_modes.PrebattleHighlightsCamera.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PrebattleHighlightsCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/prebattle_highlights_camera.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PrebattleHighlightsCamera.enable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PrebattleHighlightsCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/prebattle_highlights_camera.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PrebattleHighlightsControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "camera", 
    "disable", 
    "enable"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes.IControlMode"
  ]
}

### AvatarInputHandler.control_modes.PrebattleHighlightsControlMode.camera

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.PrebattleHighlightsControlMode"
}

### AvatarInputHandler.control_modes.PrebattleHighlightsControlMode.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PrebattleHighlightsControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 550, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.PrebattleHighlightsControlMode.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.PrebattleHighlightsControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 546, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### AvatarInputHandler.control_modes.SPECTATOR_MODE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "FOLLOW", 
    "FREECAM", 
    "NONE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.control_modes.SPGAim

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AIM_ENTRANCE_MODE", 
    "AUTO_CHANGE_AIM_MODE", 
    "SHOTS_RESULT_INDICATOR", 
    "SPG_SCALE_WIDGET", 
    "SPG_STRATEGIC_CAM_MODE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### AvatarInputHandler.control_modes.SPGAimEntranceModeOptions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "LAST", 
    "SETTINGS_OPTIONS", 
    "STRATEGIC", 
    "TRAJECTORY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### AvatarInputHandler.control_modes.STRATEGIC_CAMERA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "AERIAL", 
    "DEFAULT", 
    "TRAJECTORY"
  ], 
  "bases": [
    "__builtin__.int"
  ]
}

### AvatarInputHandler.control_modes.SniperControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "BinocularsModeDesc", 
    "_BINOCULARS_MODE_SUFFIX", 
    "_LENS_EFFECTS_ENABLED", 
    "_SniperControlMode__guiSessionProvider", 
    "_SniperControlMode__isFullStabilizationRequired", 
    "_SniperControlMode__onDescriptorDevicesChanged", 
    "_SniperControlMode__setupBinoculars", 
    "_setupCamera", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "enableLensEffects", 
    "enableSwitchAutorotationMode", 
    "getPreferredAutorotationMode", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "onAutorotationChanged", 
    "onChangeControlModeByScroll", 
    "onRecreateDevice", 
    "onSiegeStateChanged", 
    "recreateCamera", 
    "setForcedGuiControlMode", 
    "setObservedVehicle"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes._GunControlMode"
  ]
}

### AvatarInputHandler.control_modes.SniperControlMode._SniperControlMode__isFullStabilizationRequired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.SniperControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1607, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.SniperControlMode._SniperControlMode__onDescriptorDevicesChanged

- Kind: method
- Signature: (self, optDevices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.SniperControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optDevices"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1611, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.SniperControlMode._SniperControlMode__setupBinoculars

- Kind: method
- Signature: (self, optDevices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.SniperControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optDevices"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.SniperControlMode._setupCamera

- Kind: method
- Signature: (self, dataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.SniperControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1584, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.SniperControlMode.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.SniperControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.SniperControlMode.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.SniperControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.SniperControlMode.disable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.SniperControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDestroy"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.SniperControlMode.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.SniperControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### AvatarInputHandler.control_modes.SniperControlMode.enableLensEffects

- Kind: method
- Signature: (enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.SniperControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "enable"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1299, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.SniperControlMode.enableSwitchAutorotationMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.SniperControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "triggeredByKey"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.SniperControlMode.getPreferredAutorotationMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.SniperControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.SniperControlMode.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.SniperControlMode", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.SniperControlMode.handleMouseEvent

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.SniperControlMode", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dx", 
      "dy", 
      "dz"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.SniperControlMode.onAutorotationChanged

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.SniperControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1552, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.SniperControlMode.onChangeControlModeByScroll

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.SniperControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "switchToClosestDist"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1559, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.SniperControlMode.onRecreateDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.SniperControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.SniperControlMode.onSiegeStateChanged

- Kind: method
- Signature: (self, _, newState, __)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.SniperControlMode", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "_", 
      "newState", 
      "__"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1601, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.SniperControlMode.recreateCamera

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.SniperControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.SniperControlMode.setForcedGuiControlMode

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.SniperControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1580, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.SniperControlMode.setObservedVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.SniperControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.StrategicCamerasInterpolator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_StrategicCamerasInterpolator__cameraUpdate", 
    "_StrategicCamerasInterpolator__setupCamera", 
    "destroy", 
    "disable", 
    "enable"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### AvatarInputHandler.control_modes.StrategicCamerasInterpolator._StrategicCamerasInterpolator__cameraUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.StrategicCamerasInterpolator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/StrategicCamerasInterpolator.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.StrategicCamerasInterpolator._StrategicCamerasInterpolator__setupCamera

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.StrategicCamerasInterpolator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/StrategicCamerasInterpolator.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.StrategicCamerasInterpolator.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.StrategicCamerasInterpolator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/StrategicCamerasInterpolator.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.StrategicCamerasInterpolator.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.StrategicCamerasInterpolator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/StrategicCamerasInterpolator.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.StrategicCamerasInterpolator.enable

- Kind: method
- Signature: (self, initialState, finalState, initialFov, finalFov)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.StrategicCamerasInterpolator", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "initialState", 
      "finalState", 
      "initialFov", 
      "finalFov"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/StrategicCamerasInterpolator.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.StrategicControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_StrategicControlMode__handleRepeatKeyEvent", 
    "_TRAJECTORY_UPDATE_INTERVAL", 
    "disable", 
    "enable"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes._TrajectoryControlMode"
  ]
}

### AvatarInputHandler.control_modes.StrategicControlMode._StrategicControlMode__handleRepeatKeyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.StrategicControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.StrategicControlMode.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.StrategicControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.StrategicControlMode.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.StrategicControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### AvatarInputHandler.control_modes.SwitchToPlaces

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "TO_NEAR_POS", 
    "TO_RELATIVE_POS", 
    "TO_TRANSITION_DIST", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### AvatarInputHandler.control_modes.TRIGGER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "AIM", 
    "AIM_AT_VEHICLE", 
    "AREA", 
    "AUTO_AIM_AT_VEHICLE", 
    "CTRL_MODE_CHANGE", 
    "CURRENT_VEHICLE_AREA", 
    "PLAYER_CONTINUOUS_BURST_START", 
    "PLAYER_CONTINUOUS_BURST_STOP", 
    "PLAYER_DETECT_ENEMY", 
    "PLAYER_DEVICE_CRITICAL", 
    "PLAYER_DISCRETE_SHOOT", 
    "PLAYER_ENTER_SPG_SNIPER_MODE", 
    "PLAYER_ENTER_SPG_STRATEGIC_MODE", 
    "PLAYER_LEAVE_SPG_MODE", 
    "PLAYER_MOVE", 
    "PLAYER_RECEIVE_DAMAGE", 
    "PLAYER_SHOT_HIT", 
    "PLAYER_SHOT_MISSED", 
    "PLAYER_TANKMAN_SHOOTED", 
    "PLAYER_USED_AOE_EQUIPMENT", 
    "PLAYER_VEHICLE_IN_FIRE", 
    "PLAYER_VEHICLE_OBSERVED", 
    "PLAYER_VEHICLE_ON_SOFT_TERRAIN", 
    "PLAYER_VEHICLE_TRACKS_DAMAGED", 
    "SHOW_TRACER", 
    "SIXTH_SENSE", 
    "SNIPER_MODE", 
    "STUN", 
    "VEHICLE_DESTROYED", 
    "VEHICLE_VISUAL_VISIBILITY_CHANGED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.control_modes.TwinGunControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_CAMERA_CLS", 
    "_onActiveGunsChanged"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes.MultiGunGunControlMode"
  ]
}

### AvatarInputHandler.control_modes.TwinGunControlMode._onActiveGunsChanged

- Kind: method
- Signature: (self, activeGuns, switchDelay)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.TwinGunControlMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "activeGuns", 
      "switchDelay"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1688, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.VEHICLE_SIEGE_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "DEFAULT_MODE", 
    "DISABLED", 
    "ENABLED", 
    "PERSISTENT", 
    "PILLBOX_ENABLED", 
    "SIEGE_MODE", 
    "SWITCHING", 
    "SWITCHING_OFF", 
    "SWITCHING_ON", 
    "getMode", 
    "isEnabled", 
    "toString"
  ], 
  "bases": []
}

### AvatarInputHandler.control_modes.VEHICLE_SIEGE_STATE.getMode

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.VEHICLE_SIEGE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "siegeState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.VEHICLE_SIEGE_STATE.isEnabled

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.VEHICLE_SIEGE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "siegeState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.VEHICLE_SIEGE_STATE.toString

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.VEHICLE_SIEGE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "siegeState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 148, 
  "attribute_names": [
    "_Vehicle__appearanceCache", 
    "_Vehicle__checkDelayedRespawn", 
    "_Vehicle__getCollisionComponent", 
    "_Vehicle__getDynamicImpulse", 
    "_Vehicle__getImpulse", 
    "_Vehicle__initAdditionalFilters", 
    "_Vehicle__logVehicle", 
    "_Vehicle__onActivateAppearance", 
    "_Vehicle__onAppearanceReady", 
    "_Vehicle__onCreateAppearanceComponents", 
    "_Vehicle__onVehicleDeath", 
    "_Vehicle__onVehicleInfoAdded", 
    "_Vehicle__resetAppearance", 
    "_Vehicle__setDamageStickers", 
    "_Vehicle__settingsCore", 
    "_Vehicle__showDynamicCollisionEffect", 
    "_Vehicle__showStaticCollisionEffect", 
    "_Vehicle__specialSounds", 
    "_Vehicle__startWGPhysics", 
    "_Vehicle__stopExtras", 
    "_Vehicle__stopWGPhysics", 
    "_Vehicle__updateCachedStunInfo", 
    "_Vehicle__updateModifiers", 
    "_isDestructibleMayBeBroken", 
    "activeGunIndexes", 
    "addCameraCollider", 
    "addModel", 
    "battleModifiers", 
    "calcMaxComponentIdx", 
    "cameraTargetMatrix", 
    "changeVehicleExtrasSetting", 
    "collideSegmentExt", 
    "confirmTurretDetachment", 
    "deferredRespawnVehicle", 
    "delModel", 
    "drawEdge", 
    "dualGunIndex", 
    "events", 
    "getAimParams", 
    "getBounds", 
    "getDescr", 
    "getExtraHitPoint", 
    "getGunBurstParams", 
    "getMasterVehID", 
    "getMatinfo", 
    "getOptionalDevices", 
    "getServerGunAngles", 
    "getSiegeSwitchTimeLeft", 
    "getSpeed", 
    "getStunInfo", 
    "getVehicleMechanicComponent", 
    "getVseContextInstance", 
    "guiSessionProvider", 
    "hasMovingFlags", 
    "hasSpeedometer", 
    "isAlive", 
    "isEnteringWorld", 
    "isMainMultiGun", 
    "isOnFire", 
    "isPitchHullAimingAvailable", 
    "isPlayerTeam", 
    "isPostmortemViewPointDefined", 
    "isScout", 
    "isTrackWithinTrack", 
    "isTurretDetached", 
    "isTurretDetachmentConfirmationNeeded", 
    "isTurretMarkedForDetachment", 
    "isWheeledTech", 
    "label", 
    "lobbyContext", 
    "maxHealth", 
    "notifyInputKeysDown", 
    "onActiveDualGunChanged", 
    "onArenaDestroyed", 
    "onDebuffEffectApplied", 
    "onDestroy", 
    "onDynamicComponentCreated", 
    "onDynamicComponentDestroyed", 
    "onEnterWorld", 
    "onExtraHitted", 
    "onHealthChanged", 
    "onLeaveWorld", 
    "onPushed", 
    "onSiegeStateUpdated", 
    "onStaticCollision", 
    "onVehiclePickup", 
    "quickShellChangerIsActive", 
    "refreshNationalVoice", 
    "reload", 
    "removeCameraCollider", 
    "removeEdge", 
    "resetProperties", 
    "respawnVehicle", 
    "set_burnoutLevel", 
    "set_crewCompactDescrs", 
    "set_customRoleSlotTypeId", 
    "set_damageStickers", 
    "set_disabledSwitches", 
    "set_dotEffect", 
    "set_engineMode", 
    "set_enhancements", 
    "set_gunAnglesPacked", 
    "set_health", 
    "set_isBlockingCapture", 
    "set_isCrewActive", 
    "set_isHidden", 
    "set_isSpeedCapturing", 
    "set_isStrafing", 
    "set_onRespawnReloadTimeFactor", 
    "set_perks", 
    "set_perksRibbonNotify", 
    "set_postmortemViewPointName", 
    "set_publicInfo", 
    "set_publicStateModifiers", 
    "set_quickShellChangerFactor", 
    "set_remoteCamera", 
    "set_setups", 
    "set_setupsIndexes", 
    "set_siegeState", 
    "set_steeringAngles", 
    "set_stunInfo", 
    "set_vehPostProgression", 
    "set_wheelsScroll", 
    "set_wheelsState", 
    "show", 
    "showAmmoBayEffect", 
    "showCollisionEffect", 
    "showDamageFromExplosion", 
    "showDamageFromShot", 
    "showRammingEffect", 
    "showShooting", 
    "showSplashHitEffect", 
    "showVehicleCollisionEffect", 
    "speedInfo", 
    "startGUIVisual", 
    "startVisual", 
    "stopGUIVisual", 
    "stopVisual", 
    "turnoffThrottle", 
    "twinGunIndexes", 
    "typeCompDescr", 
    "updateLaserSight", 
    "updateStunInfo", 
    "updateTimeBetweenShots", 
    "wheelsScrollFilters", 
    "wheelsScrollSmoothed", 
    "wheelsSteeringFilters", 
    "wheelsSteeringSmoothed"
  ], 
  "bases": [
    "BigWorld.Entity", 
    "cgf_script.entity_dyn_components.BWEntitiyComponentTracker", 
    "vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent"
  ]
}

### AvatarInputHandler.control_modes.Vehicle._Vehicle__checkDelayedRespawn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle._Vehicle__getCollisionComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1993, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle._Vehicle__getDynamicImpulse

- Kind: method
- Signature: (self, speed, maxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "speed", 
      "maxHealth"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle._Vehicle__getImpulse

- Kind: method
- Signature: (self, speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "speed"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle._Vehicle__initAdditionalFilters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle._Vehicle__logVehicle

- Kind: method
- Signature: (self, logger, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "logger", 
      "msg"
    ], 
    "code_flags": 24655, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1752, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### AvatarInputHandler.control_modes.Vehicle._Vehicle__onActivateAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1947, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle._Vehicle__onAppearanceReady

- Kind: method
- Signature: (self, appearance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "appearance"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle._Vehicle__onCreateAppearanceComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1944, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle._Vehicle__onVehicleDeath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDeadStarted"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle._Vehicle__onVehicleInfoAdded

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 547, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle._Vehicle__resetAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 557, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle._Vehicle__setDamageStickers

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle._Vehicle__showDynamicCollisionEffect

- Kind: method
- Signature: (self, energy, destrMaxHealth, hitPoint, surfNormal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "energy", 
      "destrMaxHealth", 
      "hitPoint", 
      "surfNormal"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle._Vehicle__showStaticCollisionEffect

- Kind: method
- Signature: (self, energy, effectIdx, hitPoint, normal, isTrackCollision, damageFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "energy", 
      "effectIdx", 
      "hitPoint", 
      "normal", 
      "isTrackCollision", 
      "damageFactor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1632, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle._Vehicle__startWGPhysics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1662, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle._Vehicle__stopExtras

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1709, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle._Vehicle__stopWGPhysics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1692, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle._Vehicle__updateCachedStunInfo

- Kind: method
- Signature: (self, endTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "endTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle._Vehicle__updateModifiers

- Kind: method
- Signature: (self, addedExtras, removedExtras)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "addedExtras", 
      "removedExtras"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1717, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle._isDestructibleMayBeBroken

- Kind: method
- Signature: (self, chunkID, itemIndex, matKind, itemFilename, itemScale, vehSpeed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "chunkID", 
      "itemIndex", 
      "matKind", 
      "itemFilename", 
      "itemScale", 
      "vehSpeed"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.activeGunIndexes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

### AvatarInputHandler.control_modes.Vehicle.addCameraCollider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.addModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

### AvatarInputHandler.control_modes.Vehicle.calcMaxComponentIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.cameraTargetMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

### AvatarInputHandler.control_modes.Vehicle.changeVehicleExtrasSetting

- Kind: method
- Signature: (self, extraName, newValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "extraName", 
      "newValue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1583, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.collideSegmentExt

- Kind: method
- Signature: (self, startPoint, endPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "startPoint", 
      "endPoint"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1422, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.confirmTurretDetachment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1755, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.deferredRespawnVehicle

- Kind: method
- Signature: (vehicleObj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleObj"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.delModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1799, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.drawEdge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceSimpleEdge"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1776, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.dualGunIndex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

### AvatarInputHandler.control_modes.Vehicle.events

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

### AvatarInputHandler.control_modes.Vehicle.getAimParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.getBounds

- Kind: method
- Signature: (self, partIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "partIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.getDescr

- Kind: method
- Signature: (self, respawnCompactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "respawnCompactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.getExtraHitPoint

- Kind: method
- Signature: (self, extraIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "extraIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.getGunBurstParams

- Kind: method
- Signature: (self, gunDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gunDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1932, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.getMasterVehID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.getMatinfo

- Kind: method
- Signature: (self, partIndex, matKind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "partIndex", 
      "matKind"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.getOptionalDevices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.getServerGunAngles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.getSiegeSwitchTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.getSpeed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.getStunInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.getVehicleMechanicComponent

- Kind: method
- Signature: (self, mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mechanicKey"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.getVseContextInstance

- Kind: method
- Signature: (self, contextName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "contextName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1922, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.hasMovingFlags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

### AvatarInputHandler.control_modes.Vehicle.hasSpeedometer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

### AvatarInputHandler.control_modes.Vehicle.isAlive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.isEnteringWorld

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

### AvatarInputHandler.control_modes.Vehicle.isMainMultiGun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

### AvatarInputHandler.control_modes.Vehicle.isOnFire

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1886, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.isPitchHullAimingAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.isPlayerTeam

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

### AvatarInputHandler.control_modes.Vehicle.isPostmortemViewPointDefined

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

### AvatarInputHandler.control_modes.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

### AvatarInputHandler.control_modes.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

### AvatarInputHandler.control_modes.Vehicle.isTurretDetached

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

### AvatarInputHandler.control_modes.Vehicle.isTurretDetachmentConfirmationNeeded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

### AvatarInputHandler.control_modes.Vehicle.isTurretMarkedForDetachment

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

### AvatarInputHandler.control_modes.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

### AvatarInputHandler.control_modes.Vehicle.label

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

### AvatarInputHandler.control_modes.Vehicle.maxHealth

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

### AvatarInputHandler.control_modes.Vehicle.notifyInputKeysDown

- Kind: method
- Signature: (self, movementDir, rotationDir, handbrakeFired)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "movementDir", 
      "rotationDir", 
      "handbrakeFired"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1819, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.onActiveDualGunChanged

- Kind: method
- Signature: (self, dualGunIndex, switchTimes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dualGunIndex", 
      "switchTimes"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.onArenaDestroyed

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.onDebuffEffectApplied

- Kind: method
- Signature: (self, applied)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "applied"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 577, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.onDynamicComponentCreated

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1856, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.onDynamicComponentDestroyed

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1860, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.onEnterWorld

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.onExtraHitted

- Kind: method
- Signature: (self, extraIndex, hitPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "extraIndex", 
      "hitPoint"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.onHealthChanged

- Kind: method
- Signature: (self, newHealth, oldHealth, attackerID, attackReasonID, attackReasonExtID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "newHealth", 
      "oldHealth", 
      "attackerID", 
      "attackReasonID", 
      "attackReasonExtID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 565, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.onPushed

- Kind: method
- Signature: (self, x, z)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "x", 
      "z"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.onSiegeStateUpdated

- Kind: method
- Signature: (self, newState, timeToNextMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "newState", 
      "timeToNextMode"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.onStaticCollision

- Kind: method
- Signature: (self, energy, point, normal, miscFlags, damage, destrEffectIdx, destrMaxHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "energy", 
      "point", 
      "normal", 
      "miscFlags", 
      "damage", 
      "destrEffectIdx", 
      "destrMaxHealth"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.onVehiclePickup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.quickShellChangerIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

### AvatarInputHandler.control_modes.Vehicle.refreshNationalVoice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1527, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 337, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.removeCameraCollider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1579, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.removeEdge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceSimpleEdge"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.resetProperties

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1889, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.respawnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vID", 
      "compactDescr", 
      "outfitCompactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 456, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.set_burnoutLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.set_crewCompactDescrs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1088, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.set_customRoleSlotTypeId

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1093, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.set_damageStickers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 969, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.set_disabledSwitches

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.set_dotEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.set_engineMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1009, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.set_enhancements

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1098, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.set_gunAnglesPacked

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1020, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.set_health

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1035, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.set_isBlockingCapture

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.set_isCrewActive

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1041, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.set_isHidden

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 926, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.set_isSpeedCapturing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1052, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.set_isStrafing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.set_onRespawnReloadTimeFactor

- Kind: method
- Signature: (self, _None)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_None"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.set_perks

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.set_perksRibbonNotify

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.set_postmortemViewPointName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 913, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.set_publicInfo

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.set_publicStateModifiers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 997, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.set_quickShellChangerFactor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1870, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.set_remoteCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1919, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.set_setups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.set_setupsIndexes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.set_siegeState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.set_steeringAngles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1066, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.set_stunInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.set_vehPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.set_wheelsScroll

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1073, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.set_wheelsState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 952, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.show

- Kind: method
- Signature: (self, show)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "show"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.showAmmoBayEffect

- Kind: method
- Signature: (self, mode, fireballVolume, projectedTurretSpeed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "mode", 
      "fireballVolume", 
      "projectedTurretSpeed"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.showCollisionEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "hitPos", 
      "collisionEffectName", 
      "collisionNormal", 
      "isTracks", 
      "damageFactor", 
      "impulse", 
      "pcEnergy"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "collisionVehicle", 
      "", 
      "False", 
      "0", 
      "", 
      ""
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.showDamageFromExplosion

- Kind: method
- Signature: (self, attackerID, center, effectsIndex, damage, damageFactor, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "attackerID", 
      "center", 
      "effectsIndex", 
      "damage", 
      "damageFactor", 
      "gunInstallationIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 801, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.showDamageFromShot

- Kind: method
- Signature: (self, attackerID, hitPoints, effectsIndex, prefabEffIndex, damage, damageFactor, lastMaterialIsShield, shellVelocity, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "self", 
      "attackerID", 
      "hitPoints", 
      "effectsIndex", 
      "prefabEffIndex", 
      "damage", 
      "damageFactor", 
      "lastMaterialIsShield", 
      "shellVelocity", 
      "gunInstallationIndex"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.showRammingEffect

- Kind: method
- Signature: (self, energy, speedDiff, point)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "energy", 
      "speedDiff", 
      "point"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.showShooting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "burstCount", 
      "currentGuns", 
      "shellType", 
      "isPredictedShot"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 581, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.showSplashHitEffect

- Kind: method
- Signature: (self, effectsIndex, damageFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "effectsIndex", 
      "damageFactor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 899, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.showVehicleCollisionEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "pos", 
      "delta_spd", 
      "energy"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.speedInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

### AvatarInputHandler.control_modes.Vehicle.startGUIVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1517, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.startVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.stopGUIVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1558, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.stopVisual

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1534, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.turnoffThrottle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1825, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.twinGunIndexes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

### AvatarInputHandler.control_modes.Vehicle.typeCompDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

### AvatarInputHandler.control_modes.Vehicle.updateLaserSight

- Kind: method
- Signature: (self, vehicleID, isTakesAim, beamMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isTakesAim", 
      "beamMode"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.updateStunInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.updateTimeBetweenShots

- Kind: method
- Signature: (self, newValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newValue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/Vehicle.py", 
    "first_line": 1939, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.Vehicle.wheelsScrollFilters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

### AvatarInputHandler.control_modes.Vehicle.wheelsScrollSmoothed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

### AvatarInputHandler.control_modes.Vehicle.wheelsSteeringFilters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

### AvatarInputHandler.control_modes.Vehicle.wheelsSteeringSmoothed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes.Vehicle"
}

### AvatarInputHandler.control_modes.VideoCameraControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_VideoCameraControlMode__locationPoints", 
    "_createCamera", 
    "enable", 
    "getDesiredShotPoint", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "isSelfVehicle", 
    "onPostmortemActivation", 
    "setForcedGuiControlMode", 
    "teleport", 
    "teleportByName"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes._GunControlMode"
  ]
}

### AvatarInputHandler.control_modes.VideoCameraControlMode._createCamera

- Kind: method
- Signature: (self, cameraDataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.VideoCameraControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "cameraDataSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 451, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.VideoCameraControlMode.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.VideoCameraControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 382, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### AvatarInputHandler.control_modes.VideoCameraControlMode.getDesiredShotPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.VideoCameraControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ignoreAimingMode"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.VideoCameraControlMode.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.VideoCameraControlMode", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.VideoCameraControlMode.handleMouseEvent

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.VideoCameraControlMode", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dx", 
      "dy", 
      "dz"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.VideoCameraControlMode.isSelfVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.VideoCameraControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.VideoCameraControlMode.onPostmortemActivation

- Kind: method
- Signature: (self, eMode, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.VideoCameraControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eMode"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### AvatarInputHandler.control_modes.VideoCameraControlMode.setForcedGuiControlMode

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.VideoCameraControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "enable"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.VideoCameraControlMode.teleport

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.VideoCameraControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.VideoCameraControlMode.teleportByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes.VideoCameraControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes._GunControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "_GunControlMode__curVehicleID", 
    "_GunControlMode__sessionProvider", 
    "_aih", 
    "_aimOffset", 
    "_aimingMode", 
    "_cam", 
    "_cameraTransitionDurations", 
    "_canShot", 
    "_currentMode", 
    "_defaultOffset", 
    "_gunMarker", 
    "_handleShootCmd", 
    "_isEnabled", 
    "_lockedDown", 
    "aimingMode", 
    "camera", 
    "create", 
    "curVehicleID", 
    "currentMode", 
    "destroy", 
    "disable", 
    "enable", 
    "getAimingMode", 
    "getDesiredShotPoint", 
    "isEnabled", 
    "onRecreateDevice", 
    "prerequisites", 
    "resetAimingMode", 
    "setAimingMode", 
    "setGunMarkerFlag", 
    "updateGunMarker", 
    "updateShootingStatus"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes.IControlMode"
  ]
}

### AvatarInputHandler.control_modes._GunControlMode._handleShootCmd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes._GunControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes._GunControlMode.aimingMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes._GunControlMode"
}

### AvatarInputHandler.control_modes._GunControlMode.camera

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes._GunControlMode"
}

### AvatarInputHandler.control_modes._GunControlMode.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes._GunControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes._GunControlMode.curVehicleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes._GunControlMode"
}

### AvatarInputHandler.control_modes._GunControlMode.currentMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes._GunControlMode"
}

### AvatarInputHandler.control_modes._GunControlMode.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes._GunControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes._GunControlMode.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes._GunControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes._GunControlMode.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes._GunControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### AvatarInputHandler.control_modes._GunControlMode.getAimingMode

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes._GunControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mode"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes._GunControlMode.getDesiredShotPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes._GunControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ignoreAimingMode"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes._GunControlMode.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.control_modes._GunControlMode"
}

### AvatarInputHandler.control_modes._GunControlMode.onRecreateDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes._GunControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes._GunControlMode.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes._GunControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes._GunControlMode.resetAimingMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes._GunControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes._GunControlMode.setAimingMode

- Kind: method
- Signature: (self, enable, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes._GunControlMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enable", 
      "mode"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 291, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes._GunControlMode.setGunMarkerFlag

- Kind: method
- Signature: (self, positive, bit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes._GunControlMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "positive", 
      "bit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes._GunControlMode.updateGunMarker

- Kind: method
- Signature: (self, markerType, gunMarkerInfo, supportMarkersInfo, relaxTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes._GunControlMode", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "markerType", 
      "gunMarkerInfo", 
      "supportMarkersInfo", 
      "relaxTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes._GunControlMode.updateShootingStatus

- Kind: method
- Signature: (self, canShoot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes._GunControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "canShoot"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes._MouseVehicleRotator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ROTATION_ACTIVITY_INTERVAL", 
    "_MouseVehicleRotator__cbActivity", 
    "destroy", 
    "handleMouse", 
    "unforceRotation"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.control_modes._MouseVehicleRotator._MouseVehicleRotator__cbActivity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes._MouseVehicleRotator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2658, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes._MouseVehicleRotator.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes._MouseVehicleRotator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2583, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes._MouseVehicleRotator.handleMouse

- Kind: method
- Signature: (self, dx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes._MouseVehicleRotator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2587, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes._MouseVehicleRotator.unforceRotation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes._MouseVehicleRotator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isDestroy"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2635, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes._PostmortemSwitchType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CONTROL_MODE_CHANGE", 
    "CYCLE_VEHICLES", 
    "DIRECT_TARGETING", 
    "NONE", 
    "PLAYERS_PANEL", 
    "VIEWPOINT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### AvatarInputHandler.control_modes._TrajectoryControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "_FLOAT_SQUARE_ERROR", 
    "_SWITCH_SOUND", 
    "_TrajectoryControlMode__controllingVehicleID", 
    "_TrajectoryControlMode__dataUpdateCallback", 
    "_TrajectoryControlMode__delTrajectoryDrawer", 
    "_TrajectoryControlMode__getShotIndicatorState", 
    "_TrajectoryControlMode__initTrajectoryDrawer", 
    "_TrajectoryControlMode__interpolator", 
    "_TrajectoryControlMode__needSPGIndicatorUpdate", 
    "_TrajectoryControlMode__onGunShotChanged", 
    "_TrajectoryControlMode__onInterpolationStart", 
    "_TrajectoryControlMode__onInterpolationStop", 
    "_TrajectoryControlMode__sessionProvider", 
    "_TrajectoryControlMode__settingsCore", 
    "_TrajectoryControlMode__switchToNextControlMode", 
    "_TrajectoryControlMode__targetVehicleID", 
    "_TrajectoryControlMode__trajectoryDrawer", 
    "_TrajectoryControlMode__updateIgnoredVehicleIDs", 
    "_TrajectoryControlMode__updateInterval", 
    "_TrajectoryControlMode__updateTrajectoryData", 
    "_TrajectoryControlMode__updateTrajectoryDrawer", 
    "_nextControlMode", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "getCamDist", 
    "getCamDistRange", 
    "getCamDistRatio", 
    "getScaleParams", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "isManualBind", 
    "onChangeControlModeByScroll", 
    "onMinimapClicked", 
    "resetGunMarkers", 
    "setGUIVisible", 
    "setObservedVehicle", 
    "spgShotsIndicatorState", 
    "strategicCamera"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes._GunControlMode"
  ]
}

### AvatarInputHandler.control_modes._TrajectoryControlMode._TrajectoryControlMode__delTrajectoryDrawer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes._TrajectoryControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes._TrajectoryControlMode._TrajectoryControlMode__getShotIndicatorState

- Kind: method
- Signature: (self, shotIdx, targetPoint, shotPos, shotVel, shotGravity, player, target, shotDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes._TrajectoryControlMode", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "shotIdx", 
      "targetPoint", 
      "shotPos", 
      "shotVel", 
      "shotGravity", 
      "player", 
      "target", 
      "shotDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes._TrajectoryControlMode._TrajectoryControlMode__initTrajectoryDrawer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes._TrajectoryControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes._TrajectoryControlMode._TrajectoryControlMode__needSPGIndicatorUpdate

- Kind: method
- Signature: (self, shotDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes._TrajectoryControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shotDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes._TrajectoryControlMode._TrajectoryControlMode__onGunShotChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes._TrajectoryControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes._TrajectoryControlMode._TrajectoryControlMode__onInterpolationStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes._TrajectoryControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes._TrajectoryControlMode._TrajectoryControlMode__onInterpolationStop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes._TrajectoryControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1062, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes._TrajectoryControlMode._TrajectoryControlMode__switchToNextControlMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes._TrajectoryControlMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "switchToPos", 
      "switchToPlace"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1065, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes._TrajectoryControlMode._TrajectoryControlMode__updateIgnoredVehicleIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes._TrajectoryControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes._TrajectoryControlMode._TrajectoryControlMode__updateTrajectoryData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes._TrajectoryControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes._TrajectoryControlMode._TrajectoryControlMode__updateTrajectoryDrawer

- Kind: method
- Signature: (self, targetPoint, shotPos, shotVel, target)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes._TrajectoryControlMode", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "targetPoint", 
      "shotPos", 
      "shotVel", 
      "target"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes._TrajectoryControlMode.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes._TrajectoryControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 887, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes._TrajectoryControlMode.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes._TrajectoryControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 896, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes._TrajectoryControlMode.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes._TrajectoryControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes._TrajectoryControlMode.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes._TrajectoryControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 904, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### AvatarInputHandler.control_modes._TrajectoryControlMode.getCamDist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes._TrajectoryControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1049, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes._TrajectoryControlMode.getCamDistRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes._TrajectoryControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1056, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes._TrajectoryControlMode.getCamDistRatio

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes._TrajectoryControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1046, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes._TrajectoryControlMode.getScaleParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes._TrajectoryControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1052, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes._TrajectoryControlMode.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes._TrajectoryControlMode", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods", 
      "event"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 949, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes._TrajectoryControlMode.handleMouseEvent

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes._TrajectoryControlMode", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dx", 
      "dy", 
      "dz"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes._TrajectoryControlMode.isManualBind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes._TrajectoryControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1043, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes._TrajectoryControlMode.onChangeControlModeByScroll

- Kind: method
- Signature: (self, switchToName, switchToPos, switchToPlace)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes._TrajectoryControlMode", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "switchToName", 
      "switchToPos", 
      "switchToPlace"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes._TrajectoryControlMode.onMinimapClicked

- Kind: method
- Signature: (self, worldPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes._TrajectoryControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "worldPos"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1033, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes._TrajectoryControlMode.resetGunMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes._TrajectoryControlMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1037, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes._TrajectoryControlMode.setGUIVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes._TrajectoryControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isVisible"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 1040, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes._TrajectoryControlMode.setObservedVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.control_modes._TrajectoryControlMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 945, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes._buildTexCoord

- Kind: function
- Signature: (vec4, textureSize)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vec4", 
      "textureSize"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2709, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes._isEnabledChangeModeByScroll

- Kind: function
- Signature: (camera, aih)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "camera", 
      "aih"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes._logger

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

### AvatarInputHandler.control_modes._readCameraTransitionSettings

- Kind: function
- Signature: (cameraDataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cameraDataSec"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2681, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes._setCameraFluency

- Kind: function
- Signature: (cam, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cam", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes._sign

- Kind: function
- Signature: (val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "val"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2699, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes._swap

- Kind: function
- Signature: (data, index1, index2)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "data", 
      "index1", 
      "index2"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2725, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.collideDynamicAndStatic

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "startPoint", 
      "endPoint", 
      "exceptIDs", 
      "collisionFlags", 
      "skipGun"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "128", 
      "False"
    ], 
    "filename": "scripts/client/ProjectileMover.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.findFirst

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

### AvatarInputHandler.control_modes.getFocalPoint

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/control_modes.py", 
    "first_line": 2664, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.getSPGShotFlyTime

- Kind: function
- Signature: (targetPosition, shotVelVector, shotPos, maxDistance, shotVel, vehAttrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "targetPosition", 
      "shotVelVector", 
      "shotPos", 
      "maxDistance", 
      "shotVel", 
      "vehAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/spg_marker_helpers/spg_marker_helpers.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.getSPGShotResult

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "targetPosition", 
      "shotIdx", 
      "shotPos", 
      "shotVel", 
      "shotGravity", 
      "player", 
      "target"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/spg_marker_helpers/spg_marker_helpers.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.getShotTargetInfo

- Kind: function
- Signature: (vehicle, preferredTargetPoint, gunRotator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vehicle", 
      "preferredTargetPoint", 
      "gunRotator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/AimingSystems/__init__.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.magneticAimProcessor

- Kind: function
- Signature: (previousSimpleTarget=, previousMagneticTarget=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "previousSimpleTarget", 
      "previousMagneticTarget"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/AimingSystems/magnetic_aim.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.control_modes.namedtuple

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

### AvatarInputHandler.control_modes.partial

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

- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings._getValue (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings._readSection (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings._readUserSection (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings._setValue (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings.clearCache (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings.clearVersionedRules (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings.completeVersionedRules (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings.convert (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings.getBattleHints (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings.getCounters (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings.getFavorites (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings.getFilter (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings.getFilterDefault (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings.getFilterDefaults (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings.getManualData (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings.getNewbieHints (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings.getNotificationDefault (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings.getNotifications (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings.getSessionSettings (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings.getSettings (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings.getSettingsDefault (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings.getUIFlag (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings.isCleanPC (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings.rebindKey (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings.setBattleHints (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings.setCounters (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings.setFavorites (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings.setFilter (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings.setManualData (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings.setNewbieHints (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings.setNotifications (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings.setSessionSettings (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings.setSettings (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings.setUIFlag (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- AvatarInputHandler.control_modes.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.control_modes.ArcadeControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.ArcadeControlMode._ArcadeControlMode__activateAlternateMode (Runtime class dictionary)
- AvatarInputHandler.control_modes.ArcadeControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.ArcadeControlMode._ArcadeControlMode__getSpgAlternativeMode (Runtime class dictionary)
- AvatarInputHandler.control_modes.ArcadeControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.ArcadeControlMode._setupCamera (Runtime class dictionary)
- AvatarInputHandler.control_modes.ArcadeControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.ArcadeControlMode.alwaysReceiveKeyEvents (Runtime class dictionary)
- AvatarInputHandler.control_modes.ArcadeControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.ArcadeControlMode.create (Runtime class dictionary)
- AvatarInputHandler.control_modes.ArcadeControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.ArcadeControlMode.destroy (Runtime class dictionary)
- AvatarInputHandler.control_modes.ArcadeControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.ArcadeControlMode.enable (Runtime class dictionary)
- AvatarInputHandler.control_modes.ArcadeControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.ArcadeControlMode.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.control_modes.ArcadeControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.ArcadeControlMode.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.control_modes.ArcadeControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.ArcadeControlMode.onChangeControlModeByScroll (Runtime class dictionary)
- AvatarInputHandler.control_modes.ArcadeControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.ArcadeControlMode.onMinimapClicked (Runtime class dictionary)
- AvatarInputHandler.control_modes.ArcadeControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.ArcadeControlMode.setForcedGuiControlMode (Runtime class dictionary)
- AvatarInputHandler.control_modes.ArcadeControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.ArcadeControlMode.updateTargetedEnemiesForGuns (Runtime class dictionary)
- AvatarInputHandler.control_modes.ArcadeControlMode — DECLARES_PROPERTY → AvatarInputHandler.control_modes.ArcadeControlMode.postmortemCamParams (Runtime property descriptor)
- AvatarInputHandler.control_modes.ArcadeControlMode — INHERITS → AvatarInputHandler.control_modes._GunControlMode (Runtime class __bases__)
- AvatarInputHandler.control_modes.ArtyControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.ArtyControlMode.disable (Runtime class dictionary)
- AvatarInputHandler.control_modes.ArtyControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.ArtyControlMode.enable (Runtime class dictionary)
- AvatarInputHandler.control_modes.ArtyControlMode — INHERITS → AvatarInputHandler.control_modes._TrajectoryControlMode (Runtime class __bases__)
- AvatarInputHandler.control_modes.CTRL_MODE_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.control_modes.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.control_modes.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- AvatarInputHandler.control_modes.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.control_modes.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- AvatarInputHandler.control_modes.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.control_modes.CallbackDelayer.delayCallback (Runtime class dictionary)
- AvatarInputHandler.control_modes.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.control_modes.CallbackDelayer.destroy (Runtime class dictionary)
- AvatarInputHandler.control_modes.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.control_modes.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- AvatarInputHandler.control_modes.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.control_modes.CallbackDelayer.stopCallback (Runtime class dictionary)
- AvatarInputHandler.control_modes.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.control_modes.CameraLocationPoint — DECLARES_METHOD → AvatarInputHandler.control_modes.CameraLocationPoint.keyForSortLocationPoint (Runtime class dictionary)
- AvatarInputHandler.control_modes.CameraLocationPoint — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.control_modes.DeathFreeCamMode — DECLARES_METHOD → AvatarInputHandler.control_modes.DeathFreeCamMode._DeathFreeCamMode__changeVehicle (Runtime class dictionary)
- AvatarInputHandler.control_modes.DeathFreeCamMode — DECLARES_METHOD → AvatarInputHandler.control_modes.DeathFreeCamMode._DeathFreeCamMode__getAliveAllies (Runtime class dictionary)
- AvatarInputHandler.control_modes.DeathFreeCamMode — DECLARES_METHOD → AvatarInputHandler.control_modes.DeathFreeCamMode._DeathFreeCamMode__onMarkersManagerMarkersCreated (Runtime class dictionary)
- AvatarInputHandler.control_modes.DeathFreeCamMode — DECLARES_METHOD → AvatarInputHandler.control_modes.DeathFreeCamMode._DeathFreeCamMode__onRespawnInfoUpdated (Runtime class dictionary)
- AvatarInputHandler.control_modes.DeathFreeCamMode — DECLARES_METHOD → AvatarInputHandler.control_modes.DeathFreeCamMode._DeathFreeCamMode__onVehicleFeedbackReceived (Runtime class dictionary)
- AvatarInputHandler.control_modes.DeathFreeCamMode — DECLARES_METHOD → AvatarInputHandler.control_modes.DeathFreeCamMode._createCamera (Runtime class dictionary)
- AvatarInputHandler.control_modes.DeathFreeCamMode — DECLARES_METHOD → AvatarInputHandler.control_modes.DeathFreeCamMode._raycastToTarget (Runtime class dictionary)
- AvatarInputHandler.control_modes.DeathFreeCamMode — DECLARES_METHOD → AvatarInputHandler.control_modes.DeathFreeCamMode.alwaysReceiveKeyEvents (Runtime class dictionary)
- AvatarInputHandler.control_modes.DeathFreeCamMode — DECLARES_METHOD → AvatarInputHandler.control_modes.DeathFreeCamMode.canObserveVehicle (Runtime class dictionary)
- AvatarInputHandler.control_modes.DeathFreeCamMode — DECLARES_METHOD → AvatarInputHandler.control_modes.DeathFreeCamMode.destroy (Runtime class dictionary)
- AvatarInputHandler.control_modes.DeathFreeCamMode — DECLARES_METHOD → AvatarInputHandler.control_modes.DeathFreeCamMode.disable (Runtime class dictionary)
- AvatarInputHandler.control_modes.DeathFreeCamMode — DECLARES_METHOD → AvatarInputHandler.control_modes.DeathFreeCamMode.enable (Runtime class dictionary)
- AvatarInputHandler.control_modes.DeathFreeCamMode — DECLARES_METHOD → AvatarInputHandler.control_modes.DeathFreeCamMode.getVehicleFollowTarget (Runtime class dictionary)
- AvatarInputHandler.control_modes.DeathFreeCamMode — DECLARES_METHOD → AvatarInputHandler.control_modes.DeathFreeCamMode.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.control_modes.DeathFreeCamMode — DECLARES_METHOD → AvatarInputHandler.control_modes.DeathFreeCamMode.isAttachedOnVehicle (Runtime class dictionary)
- AvatarInputHandler.control_modes.DeathFreeCamMode — DECLARES_METHOD → AvatarInputHandler.control_modes.DeathFreeCamMode.isSelfVehicle (Runtime class dictionary)
- AvatarInputHandler.control_modes.DeathFreeCamMode — DECLARES_METHOD → AvatarInputHandler.control_modes.DeathFreeCamMode.onSwitchViewpoint (Runtime class dictionary)
- AvatarInputHandler.control_modes.DeathFreeCamMode — DECLARES_METHOD → AvatarInputHandler.control_modes.DeathFreeCamMode.overridePose (Runtime class dictionary)
- AvatarInputHandler.control_modes.DeathFreeCamMode — DECLARES_METHOD → AvatarInputHandler.control_modes.DeathFreeCamMode.selectPlayer (Runtime class dictionary)
- AvatarInputHandler.control_modes.DeathFreeCamMode — DECLARES_METHOD → AvatarInputHandler.control_modes.DeathFreeCamMode.setForcedGuiControlMode (Runtime class dictionary)
- AvatarInputHandler.control_modes.DeathFreeCamMode — DECLARES_METHOD → AvatarInputHandler.control_modes.DeathFreeCamMode.showFreeCamHints (Runtime class dictionary)
- AvatarInputHandler.control_modes.DeathFreeCamMode — INHERITS → AvatarInputHandler.control_modes.VideoCameraControlMode (Runtime class __bases__)
- AvatarInputHandler.control_modes.DeathFreeCamMode — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.control_modes.DebugControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.DebugControlMode.create (Runtime class dictionary)
- AvatarInputHandler.control_modes.DebugControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.DebugControlMode.destroy (Runtime class dictionary)
- AvatarInputHandler.control_modes.DebugControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.DebugControlMode.disable (Runtime class dictionary)
- AvatarInputHandler.control_modes.DebugControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.DebugControlMode.enable (Runtime class dictionary)
- AvatarInputHandler.control_modes.DebugControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.DebugControlMode.getCameraPosition (Runtime class dictionary)
- AvatarInputHandler.control_modes.DebugControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.DebugControlMode.getEnabled (Runtime class dictionary)
- AvatarInputHandler.control_modes.DebugControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.DebugControlMode.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.control_modes.DebugControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.DebugControlMode.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.control_modes.DebugControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.DebugControlMode.isManualBind (Runtime class dictionary)
- AvatarInputHandler.control_modes.DebugControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.DebugControlMode.isSelfVehicle (Runtime class dictionary)
- AvatarInputHandler.control_modes.DebugControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.DebugControlMode.setCameraPosition (Runtime class dictionary)
- AvatarInputHandler.control_modes.DebugControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.DebugControlMode.setForcedGuiControlMode (Runtime class dictionary)
- AvatarInputHandler.control_modes.DebugControlMode — DECLARES_PROPERTY → AvatarInputHandler.control_modes.DebugControlMode.camera (Runtime property descriptor)
- AvatarInputHandler.control_modes.DebugControlMode — INHERITS → AvatarInputHandler.control_modes.IControlMode (Runtime class __bases__)
- AvatarInputHandler.control_modes.DualGunControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.DualGunControlMode._onActiveGunsChanged (Runtime class dictionary)
- AvatarInputHandler.control_modes.DualGunControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.DualGunControlMode.alwaysReceiveKeyEvents (Runtime class dictionary)
- AvatarInputHandler.control_modes.DualGunControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.DualGunControlMode.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.control_modes.DualGunControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.DualGunControlMode.setForcedGuiControlMode (Runtime class dictionary)
- AvatarInputHandler.control_modes.DualGunControlMode — INHERITS → AvatarInputHandler.control_modes.MultiGunGunControlMode (Runtime class __bases__)
- AvatarInputHandler.control_modes.ENTITY_IN_FOCUS_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.control_modes.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.control_modes.EmptyControlMode — INHERITS → AvatarInputHandler.control_modes.IControlMode (Runtime class __bases__)
- AvatarInputHandler.control_modes.Enum — DECLARES_METHOD → AvatarInputHandler.control_modes.Enum._convert (Runtime class dictionary)
- AvatarInputHandler.control_modes.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.control_modes.FEEDBACK_EVENT_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.control_modes.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.control_modes.FreeVideoCamera._FreeVideoCamera__getSideCollisions (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.control_modes.FreeVideoCamera._FreeVideoCamera__handleAdvancedCollision (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.control_modes.FreeVideoCamera._FreeVideoCamera__initMovementSensors (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.control_modes.FreeVideoCamera._FreeVideoCamera__onMappingChanged (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.control_modes.FreeVideoCamera._FreeVideoCamera__raycastTo (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.control_modes.FreeVideoCamera._FreeVideoCamera__readCollisionSettings (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.control_modes.FreeVideoCamera._FreeVideoCamera__updateProperties (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.control_modes.FreeVideoCamera._applyMouseSensitivityFromAccount (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.control_modes.FreeVideoCamera._checkSpaceBounds (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.control_modes.FreeVideoCamera._getConfigsKey (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.control_modes.FreeVideoCamera._getMouseSensitivitySettingKey (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.control_modes.FreeVideoCamera._handleCollision (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.control_modes.FreeVideoCamera._isKeyPressed (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.control_modes.FreeVideoCamera._makeCfg (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.control_modes.FreeVideoCamera._readBaseCfg (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.control_modes.FreeVideoCamera._readCfg (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.control_modes.FreeVideoCamera._readConfigs (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.control_modes.FreeVideoCamera._readMovementSettings (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.control_modes.FreeVideoCamera._readRotationSettings (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.control_modes.FreeVideoCamera._readUserCfg (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.control_modes.FreeVideoCamera._update (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.control_modes.FreeVideoCamera.destroy (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.control_modes.FreeVideoCamera.disable (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.control_modes.FreeVideoCamera.enable (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.control_modes.FreeVideoCamera.getAlignerToLandClass (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.control_modes.FreeVideoCamera.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.control_modes.FreeVideoCamera.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.control_modes.FreeVideoCamera.reload (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.control_modes.FreeVideoCamera.setHeight (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.control_modes.FreeVideoCamera.setMinMaxHeight (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.control_modes.FreeVideoCamera.setUserConfigValue (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.control_modes.FreeVideoCamera.writeUserPreferences (Runtime class dictionary)
- AvatarInputHandler.control_modes.FreeVideoCamera — DECLARES_PROPERTY → AvatarInputHandler.control_modes.FreeVideoCamera.aimingSystem (Runtime property descriptor)
- AvatarInputHandler.control_modes.FreeVideoCamera — DECLARES_PROPERTY → AvatarInputHandler.control_modes.FreeVideoCamera.camera (Runtime property descriptor)
- AvatarInputHandler.control_modes.FreeVideoCamera — INHERITS → AvatarInputHandler.DynamicCameras.CameraWithSettings (Runtime class __bases__)
- AvatarInputHandler.control_modes.FreeVideoCamera — INHERITS → AvatarInputHandler.VideoCamera.VideoCamera (Runtime class __bases__)
- AvatarInputHandler.control_modes.GUN_MARKER_FLAG — INHERITS → __builtin__.int (Runtime class __bases__)
- AvatarInputHandler.control_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.control_modes.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.control_modes.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.control_modes.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.control_modes.IBattleSessionProvider.exit (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.control_modes.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.control_modes.IBattleSessionProvider.getCtx (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.control_modes.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.control_modes.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.control_modes.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.control_modes.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.control_modes.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.control_modes.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.control_modes.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.control_modes.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.control_modes.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.control_modes.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.control_modes.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.control_modes.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.control_modes.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.control_modes.IBattleSessionProvider.start (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.control_modes.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.control_modes.IBattleSessionProvider.stop (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.control_modes.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.control_modes.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.control_modes.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.control_modes.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.control_modes.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.control_modes.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.control_modes.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- AvatarInputHandler.control_modes.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.control_modes.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- AvatarInputHandler.control_modes.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.control_modes.IBattleSessionProvider.battleCache (Runtime property descriptor)
- AvatarInputHandler.control_modes.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.control_modes.IBattleSessionProvider.dynamic (Runtime property descriptor)
- AvatarInputHandler.control_modes.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.control_modes.IBattleSessionProvider.invitations (Runtime property descriptor)
- AvatarInputHandler.control_modes.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.control_modes.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- AvatarInputHandler.control_modes.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.control_modes.IBattleSessionProvider.shared (Runtime property descriptor)
- AvatarInputHandler.control_modes.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.control_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.IControlMode.alwaysReceiveKeyEvents (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.IControlMode.create (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.IControlMode.destroy (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.IControlMode.disable (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.IControlMode.enable (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.IControlMode.enableSwitchAutorotationMode (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.IControlMode.getAimingMode (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.IControlMode.getDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.IControlMode.getPreferredAutorotationMode (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.IControlMode.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.IControlMode.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.IControlMode.isManualBind (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.IControlMode.isSelfVehicle (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.IControlMode.onAutorotationChanged (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.IControlMode.onMinimapClicked (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.IControlMode.onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.IControlMode.onSwitchViewpoint (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.IControlMode.prerequisites (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.IControlMode.resetAimingMode (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.IControlMode.resetGunMarkers (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.IControlMode.selectPlayer (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.IControlMode.selectViewPoint (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.IControlMode.setAimingMode (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.IControlMode.setForcedGuiControlMode (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.IControlMode.setGUIVisible (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.IControlMode.setGunMarkerFlag (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.IControlMode.setObservedVehicle (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.IControlMode.updateGunMarker (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.IControlMode.updateShootingStatus (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.IControlMode.updateTargetedEnemiesForGuns (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.IControlMode.updateTrajectory (Runtime class dictionary)
- AvatarInputHandler.control_modes.IControlMode — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.control_modes.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.control_modes.ISettingsCore.applySetting (Runtime class dictionary)
- AvatarInputHandler.control_modes.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.control_modes.ISettingsCore.applySettings (Runtime class dictionary)
- AvatarInputHandler.control_modes.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.control_modes.ISettingsCore.applyStorages (Runtime class dictionary)
- AvatarInputHandler.control_modes.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.control_modes.ISettingsCore.clear (Runtime class dictionary)
- AvatarInputHandler.control_modes.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.control_modes.ISettingsCore.clearStorages (Runtime class dictionary)
- AvatarInputHandler.control_modes.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.control_modes.ISettingsCore.confirmChanges (Runtime class dictionary)
- AvatarInputHandler.control_modes.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.control_modes.ISettingsCore.fini (Runtime class dictionary)
- AvatarInputHandler.control_modes.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.control_modes.ISettingsCore.getApplyMethod (Runtime class dictionary)
- AvatarInputHandler.control_modes.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.control_modes.ISettingsCore.getSetting (Runtime class dictionary)
- AvatarInputHandler.control_modes.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.control_modes.ISettingsCore.init (Runtime class dictionary)
- AvatarInputHandler.control_modes.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.control_modes.ISettingsCore.isSettingChanged (Runtime class dictionary)
- AvatarInputHandler.control_modes.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.control_modes.ISettingsCore.packSettings (Runtime class dictionary)
- AvatarInputHandler.control_modes.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.control_modes.ISettingsCore.previewSetting (Runtime class dictionary)
- AvatarInputHandler.control_modes.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.control_modes.ISettingsCore.revertSettings (Runtime class dictionary)
- AvatarInputHandler.control_modes.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.control_modes.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- AvatarInputHandler.control_modes.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.control_modes.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- AvatarInputHandler.control_modes.ISettingsCore — DECLARES_PROPERTY → AvatarInputHandler.control_modes.ISettingsCore.interfaceScale (Runtime property descriptor)
- AvatarInputHandler.control_modes.ISettingsCore — DECLARES_PROPERTY → AvatarInputHandler.control_modes.ISettingsCore.isReady (Runtime property descriptor)
- AvatarInputHandler.control_modes.ISettingsCore — DECLARES_PROPERTY → AvatarInputHandler.control_modes.ISettingsCore.options (Runtime property descriptor)
- AvatarInputHandler.control_modes.ISettingsCore — DECLARES_PROPERTY → AvatarInputHandler.control_modes.ISettingsCore.serverSettings (Runtime property descriptor)
- AvatarInputHandler.control_modes.ISettingsCore — DECLARES_PROPERTY → AvatarInputHandler.control_modes.ISettingsCore.storages (Runtime property descriptor)
- AvatarInputHandler.control_modes.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.control_modes.MagneticAimSettings — DECLARES_METHOD → AvatarInputHandler.control_modes.MagneticAimSettings.getMagneticAngle (Runtime class dictionary)
- AvatarInputHandler.control_modes.MagneticAimSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.control_modes.MultiGunGunControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.MultiGunGunControlMode._MultiGunGunControlMode__onVehicleFeedbackReceived (Runtime class dictionary)
- AvatarInputHandler.control_modes.MultiGunGunControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.MultiGunGunControlMode._onActiveGunsChanged (Runtime class dictionary)
- AvatarInputHandler.control_modes.MultiGunGunControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.MultiGunGunControlMode._setupCamera (Runtime class dictionary)
- AvatarInputHandler.control_modes.MultiGunGunControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.MultiGunGunControlMode.disable (Runtime class dictionary)
- AvatarInputHandler.control_modes.MultiGunGunControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.MultiGunGunControlMode.enable (Runtime class dictionary)
- AvatarInputHandler.control_modes.MultiGunGunControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.MultiGunGunControlMode.updateTargetedEnemiesForGuns (Runtime class dictionary)
- AvatarInputHandler.control_modes.MultiGunGunControlMode — INHERITS → AvatarInputHandler.control_modes.SniperControlMode (Runtime class __bases__)
- AvatarInputHandler.control_modes.POSTMORTEM_MODIFIERS — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__canSwitchVehicle (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__connectToArena (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__disconnectFromArena (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__doPreBind (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__fakeSwitchToVehicle (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__finishCameraTransition (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__getCameraTransitionDuration (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__getInitialVehicleID (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__getValidVehicleID (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__getVehicleMatrix (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__handleVehicleChange (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__hasCameraTransitionDuration (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__isVehicleSwitchFailed (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__onArenaVehicleKilled (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__onPeriodChange (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__onRespawnInfoUpdated (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__onVehicleFeedbackReceived (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__onVehicleLeaveWorld (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__processRespawn (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__resetSwitchType (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__setCurrentVehicleID (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__startPostmortemDelay (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__switch (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__switchToVehicle (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__switchToViewpoint (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.PostMortemControlMode._PostMortemControlMode__transitionToCurrentVehicle (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.PostMortemControlMode._destroyPostmortemDelay (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.PostMortemControlMode._isPostmortemDelayEnabled (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.PostMortemControlMode._onMatrixBound (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.PostMortemControlMode._onPostmortemDelayStart (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.PostMortemControlMode._onPostmortemDelayStop (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.PostMortemControlMode._switchToCtrlMode (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.PostMortemControlMode.create (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.PostMortemControlMode.destroy (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.PostMortemControlMode.disable (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.PostMortemControlMode.enable (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.PostMortemControlMode.getIsPostmortemDelayEnabled (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.PostMortemControlMode.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.PostMortemControlMode.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.PostMortemControlMode.isSelfVehicle (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.PostMortemControlMode.onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.PostMortemControlMode.onSwitchViewpoint (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.PostMortemControlMode.prerequisites (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.PostMortemControlMode.selectPlayer (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.PostMortemControlMode.selectViewPoint (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.PostMortemControlMode.setGUIVisible (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.PostMortemControlMode.setIsPostmortemDelayEnabled (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_PROPERTY → AvatarInputHandler.control_modes.PostMortemControlMode.aimingMode (Runtime property descriptor)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_PROPERTY → AvatarInputHandler.control_modes.PostMortemControlMode.altTargetMode (Runtime property descriptor)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_PROPERTY → AvatarInputHandler.control_modes.PostMortemControlMode.camera (Runtime property descriptor)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_PROPERTY → AvatarInputHandler.control_modes.PostMortemControlMode.curPostmortemDelay (Runtime property descriptor)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_PROPERTY → AvatarInputHandler.control_modes.PostMortemControlMode.curVehicleID (Runtime property descriptor)
- AvatarInputHandler.control_modes.PostMortemControlMode — DECLARES_PROPERTY → AvatarInputHandler.control_modes.PostMortemControlMode.isEnabled (Runtime property descriptor)
- AvatarInputHandler.control_modes.PostMortemControlMode — INHERITS → AvatarInputHandler.control_modes.IControlMode (Runtime class __bases__)
- AvatarInputHandler.control_modes.PostMortemControlMode — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.control_modes.PostmortemDelay — DECLARES_METHOD → AvatarInputHandler.control_modes.PostmortemDelay._PostmortemDelay__cancelWait (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostmortemDelay — DECLARES_METHOD → AvatarInputHandler.control_modes.PostmortemDelay._PostmortemDelay__fadeScreen (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostmortemDelay — DECLARES_METHOD → AvatarInputHandler.control_modes.PostmortemDelay._PostmortemDelay__moveCameraTo (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostmortemDelay — DECLARES_METHOD → AvatarInputHandler.control_modes.PostmortemDelay._PostmortemDelay__onContinueBattle (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostmortemDelay — DECLARES_METHOD → AvatarInputHandler.control_modes.PostmortemDelay._PostmortemDelay__onKillerVisionFinished (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostmortemDelay — DECLARES_METHOD → AvatarInputHandler.control_modes.PostmortemDelay._PostmortemDelay__onRoundFinished (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostmortemDelay — DECLARES_METHOD → AvatarInputHandler.control_modes.PostmortemDelay._PostmortemDelay__onVehicleLeaveWorld (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostmortemDelay — DECLARES_METHOD → AvatarInputHandler.control_modes.PostmortemDelay._PostmortemDelay__setCameraSettings (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostmortemDelay — DECLARES_METHOD → AvatarInputHandler.control_modes.PostmortemDelay._PostmortemDelay__showChoiceWindow (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostmortemDelay — DECLARES_METHOD → AvatarInputHandler.control_modes.PostmortemDelay._PostmortemDelay__startKillerVision (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostmortemDelay — DECLARES_METHOD → AvatarInputHandler.control_modes.PostmortemDelay._PostmortemDelay__tryStartKillerVision (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostmortemDelay — DECLARES_METHOD → AvatarInputHandler.control_modes.PostmortemDelay.destroy (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostmortemDelay — DECLARES_METHOD → AvatarInputHandler.control_modes.PostmortemDelay.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostmortemDelay — DECLARES_METHOD → AvatarInputHandler.control_modes.PostmortemDelay.start (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostmortemDelay — DECLARES_METHOD → AvatarInputHandler.control_modes.PostmortemDelay.stop (Runtime class dictionary)
- AvatarInputHandler.control_modes.PostmortemDelay — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.control_modes.PrebattleHighlightsCamera — DECLARES_METHOD → AvatarInputHandler.control_modes.PrebattleHighlightsCamera._PrebattleHighlightsCamera__applyCameraSettings (Runtime class dictionary)
- AvatarInputHandler.control_modes.PrebattleHighlightsCamera — DECLARES_METHOD → AvatarInputHandler.control_modes.PrebattleHighlightsCamera._PrebattleHighlightsCamera__getPBHCameraGo (Runtime class dictionary)
- AvatarInputHandler.control_modes.PrebattleHighlightsCamera — DECLARES_METHOD → AvatarInputHandler.control_modes.PrebattleHighlightsCamera._PrebattleHighlightsCamera__subscribeOnSeqEvents (Runtime class dictionary)
- AvatarInputHandler.control_modes.PrebattleHighlightsCamera — DECLARES_METHOD → AvatarInputHandler.control_modes.PrebattleHighlightsCamera._PrebattleHighlightsCamera__tryToChangeCamera (Runtime class dictionary)
- AvatarInputHandler.control_modes.PrebattleHighlightsCamera — DECLARES_METHOD → AvatarInputHandler.control_modes.PrebattleHighlightsCamera.disable (Runtime class dictionary)
- AvatarInputHandler.control_modes.PrebattleHighlightsCamera — DECLARES_METHOD → AvatarInputHandler.control_modes.PrebattleHighlightsCamera.enable (Runtime class dictionary)
- AvatarInputHandler.control_modes.PrebattleHighlightsCamera — DECLARES_PROPERTY → AvatarInputHandler.control_modes.PrebattleHighlightsCamera.aimingSystem (Runtime property descriptor)
- AvatarInputHandler.control_modes.PrebattleHighlightsCamera — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.control_modes.PrebattleHighlightsControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.PrebattleHighlightsControlMode.disable (Runtime class dictionary)
- AvatarInputHandler.control_modes.PrebattleHighlightsControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.PrebattleHighlightsControlMode.enable (Runtime class dictionary)
- AvatarInputHandler.control_modes.PrebattleHighlightsControlMode — DECLARES_PROPERTY → AvatarInputHandler.control_modes.PrebattleHighlightsControlMode.camera (Runtime property descriptor)
- AvatarInputHandler.control_modes.PrebattleHighlightsControlMode — INHERITS → AvatarInputHandler.control_modes.IControlMode (Runtime class __bases__)
- AvatarInputHandler.control_modes.SPECTATOR_MODE — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.control_modes.SPGAimEntranceModeOptions — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- AvatarInputHandler.control_modes.SPGAim — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- AvatarInputHandler.control_modes.STRATEGIC_CAMERA — INHERITS → __builtin__.int (Runtime class __bases__)
- AvatarInputHandler.control_modes.SniperControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.SniperControlMode._SniperControlMode__isFullStabilizationRequired (Runtime class dictionary)
- AvatarInputHandler.control_modes.SniperControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.SniperControlMode._SniperControlMode__onDescriptorDevicesChanged (Runtime class dictionary)
- AvatarInputHandler.control_modes.SniperControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.SniperControlMode._SniperControlMode__setupBinoculars (Runtime class dictionary)
- AvatarInputHandler.control_modes.SniperControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.SniperControlMode._setupCamera (Runtime class dictionary)
- AvatarInputHandler.control_modes.SniperControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.SniperControlMode.create (Runtime class dictionary)
- AvatarInputHandler.control_modes.SniperControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.SniperControlMode.destroy (Runtime class dictionary)
- AvatarInputHandler.control_modes.SniperControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.SniperControlMode.disable (Runtime class dictionary)
- AvatarInputHandler.control_modes.SniperControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.SniperControlMode.enable (Runtime class dictionary)
- AvatarInputHandler.control_modes.SniperControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.SniperControlMode.enableLensEffects (Runtime class dictionary)
- AvatarInputHandler.control_modes.SniperControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.SniperControlMode.enableSwitchAutorotationMode (Runtime class dictionary)
- AvatarInputHandler.control_modes.SniperControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.SniperControlMode.getPreferredAutorotationMode (Runtime class dictionary)
- AvatarInputHandler.control_modes.SniperControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.SniperControlMode.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.control_modes.SniperControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.SniperControlMode.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.control_modes.SniperControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.SniperControlMode.onAutorotationChanged (Runtime class dictionary)
- AvatarInputHandler.control_modes.SniperControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.SniperControlMode.onChangeControlModeByScroll (Runtime class dictionary)
- AvatarInputHandler.control_modes.SniperControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.SniperControlMode.onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.control_modes.SniperControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.SniperControlMode.onSiegeStateChanged (Runtime class dictionary)
- AvatarInputHandler.control_modes.SniperControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.SniperControlMode.recreateCamera (Runtime class dictionary)
- AvatarInputHandler.control_modes.SniperControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.SniperControlMode.setForcedGuiControlMode (Runtime class dictionary)
- AvatarInputHandler.control_modes.SniperControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.SniperControlMode.setObservedVehicle (Runtime class dictionary)
- AvatarInputHandler.control_modes.SniperControlMode — INHERITS → AvatarInputHandler.control_modes._GunControlMode (Runtime class __bases__)
- AvatarInputHandler.control_modes.StrategicCamerasInterpolator — DECLARES_METHOD → AvatarInputHandler.control_modes.StrategicCamerasInterpolator._StrategicCamerasInterpolator__cameraUpdate (Runtime class dictionary)
- AvatarInputHandler.control_modes.StrategicCamerasInterpolator — DECLARES_METHOD → AvatarInputHandler.control_modes.StrategicCamerasInterpolator._StrategicCamerasInterpolator__setupCamera (Runtime class dictionary)
- AvatarInputHandler.control_modes.StrategicCamerasInterpolator — DECLARES_METHOD → AvatarInputHandler.control_modes.StrategicCamerasInterpolator.destroy (Runtime class dictionary)
- AvatarInputHandler.control_modes.StrategicCamerasInterpolator — DECLARES_METHOD → AvatarInputHandler.control_modes.StrategicCamerasInterpolator.disable (Runtime class dictionary)
- AvatarInputHandler.control_modes.StrategicCamerasInterpolator — DECLARES_METHOD → AvatarInputHandler.control_modes.StrategicCamerasInterpolator.enable (Runtime class dictionary)
- AvatarInputHandler.control_modes.StrategicCamerasInterpolator — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.control_modes.StrategicControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.StrategicControlMode._StrategicControlMode__handleRepeatKeyEvent (Runtime class dictionary)
- AvatarInputHandler.control_modes.StrategicControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.StrategicControlMode.disable (Runtime class dictionary)
- AvatarInputHandler.control_modes.StrategicControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.StrategicControlMode.enable (Runtime class dictionary)
- AvatarInputHandler.control_modes.StrategicControlMode — INHERITS → AvatarInputHandler.control_modes._TrajectoryControlMode (Runtime class __bases__)
- AvatarInputHandler.control_modes.SwitchToPlaces — INHERITS → enum.Enum (Runtime class __bases__)
- AvatarInputHandler.control_modes.TRIGGER_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.control_modes.TwinGunControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.TwinGunControlMode._onActiveGunsChanged (Runtime class dictionary)
- AvatarInputHandler.control_modes.TwinGunControlMode — INHERITS → AvatarInputHandler.control_modes.MultiGunGunControlMode (Runtime class __bases__)
- AvatarInputHandler.control_modes.VEHICLE_SIEGE_STATE — DECLARES_METHOD → AvatarInputHandler.control_modes.VEHICLE_SIEGE_STATE.getMode (Runtime class dictionary)
- AvatarInputHandler.control_modes.VEHICLE_SIEGE_STATE — DECLARES_METHOD → AvatarInputHandler.control_modes.VEHICLE_SIEGE_STATE.isEnabled (Runtime class dictionary)
- AvatarInputHandler.control_modes.VEHICLE_SIEGE_STATE — DECLARES_METHOD → AvatarInputHandler.control_modes.VEHICLE_SIEGE_STATE.toString (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle._Vehicle__checkDelayedRespawn (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle._Vehicle__getCollisionComponent (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle._Vehicle__getDynamicImpulse (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle._Vehicle__getImpulse (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle._Vehicle__initAdditionalFilters (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle._Vehicle__logVehicle (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle._Vehicle__onActivateAppearance (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle._Vehicle__onAppearanceReady (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle._Vehicle__onCreateAppearanceComponents (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle._Vehicle__onVehicleDeath (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle._Vehicle__onVehicleInfoAdded (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle._Vehicle__resetAppearance (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle._Vehicle__setDamageStickers (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle._Vehicle__showDynamicCollisionEffect (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle._Vehicle__showStaticCollisionEffect (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle._Vehicle__startWGPhysics (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle._Vehicle__stopExtras (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle._Vehicle__stopWGPhysics (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle._Vehicle__updateCachedStunInfo (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle._Vehicle__updateModifiers (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle._isDestructibleMayBeBroken (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.addCameraCollider (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.addModel (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.calcMaxComponentIdx (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.changeVehicleExtrasSetting (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.collideSegmentExt (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.confirmTurretDetachment (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.deferredRespawnVehicle (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.delModel (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.drawEdge (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.getAimParams (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.getBounds (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.getDescr (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.getExtraHitPoint (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.getGunBurstParams (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.getMasterVehID (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.getMatinfo (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.getOptionalDevices (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.getServerGunAngles (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.getSiegeSwitchTimeLeft (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.getSpeed (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.getStunInfo (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.getVehicleMechanicComponent (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.getVseContextInstance (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.isAlive (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.isOnFire (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.isPitchHullAimingAvailable (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.notifyInputKeysDown (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.onActiveDualGunChanged (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.onArenaDestroyed (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.onDebuffEffectApplied (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.onDestroy (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.onDynamicComponentCreated (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.onDynamicComponentDestroyed (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.onEnterWorld (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.onExtraHitted (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.onHealthChanged (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.onLeaveWorld (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.onPushed (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.onSiegeStateUpdated (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.onStaticCollision (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.onVehiclePickup (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.refreshNationalVoice (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.reload (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.removeCameraCollider (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.removeEdge (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.resetProperties (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.respawnVehicle (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.set_burnoutLevel (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.set_crewCompactDescrs (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.set_customRoleSlotTypeId (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.set_damageStickers (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.set_disabledSwitches (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.set_dotEffect (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.set_engineMode (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.set_enhancements (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.set_gunAnglesPacked (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.set_health (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.set_isBlockingCapture (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.set_isCrewActive (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.set_isHidden (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.set_isSpeedCapturing (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.set_isStrafing (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.set_onRespawnReloadTimeFactor (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.set_perks (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.set_perksRibbonNotify (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.set_postmortemViewPointName (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.set_publicInfo (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.set_publicStateModifiers (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.set_quickShellChangerFactor (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.set_remoteCamera (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.set_setups (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.set_setupsIndexes (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.set_siegeState (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.set_steeringAngles (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.set_stunInfo (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.set_vehPostProgression (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.set_wheelsScroll (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.set_wheelsState (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.show (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.showAmmoBayEffect (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.showCollisionEffect (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.showDamageFromExplosion (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.showDamageFromShot (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.showRammingEffect (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.showShooting (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.showSplashHitEffect (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.showVehicleCollisionEffect (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.startGUIVisual (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.startVisual (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.stopGUIVisual (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.stopVisual (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.turnoffThrottle (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.updateLaserSight (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.updateStunInfo (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_METHOD → AvatarInputHandler.control_modes.Vehicle.updateTimeBetweenShots (Runtime class dictionary)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_PROPERTY → AvatarInputHandler.control_modes.Vehicle.activeGunIndexes (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_PROPERTY → AvatarInputHandler.control_modes.Vehicle.battleModifiers (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_PROPERTY → AvatarInputHandler.control_modes.Vehicle.cameraTargetMatrix (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_PROPERTY → AvatarInputHandler.control_modes.Vehicle.dualGunIndex (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_PROPERTY → AvatarInputHandler.control_modes.Vehicle.events (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_PROPERTY → AvatarInputHandler.control_modes.Vehicle.hasMovingFlags (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_PROPERTY → AvatarInputHandler.control_modes.Vehicle.hasSpeedometer (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_PROPERTY → AvatarInputHandler.control_modes.Vehicle.isEnteringWorld (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_PROPERTY → AvatarInputHandler.control_modes.Vehicle.isMainMultiGun (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_PROPERTY → AvatarInputHandler.control_modes.Vehicle.isPlayerTeam (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_PROPERTY → AvatarInputHandler.control_modes.Vehicle.isPostmortemViewPointDefined (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_PROPERTY → AvatarInputHandler.control_modes.Vehicle.isScout (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_PROPERTY → AvatarInputHandler.control_modes.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_PROPERTY → AvatarInputHandler.control_modes.Vehicle.isTurretDetached (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_PROPERTY → AvatarInputHandler.control_modes.Vehicle.isTurretDetachmentConfirmationNeeded (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_PROPERTY → AvatarInputHandler.control_modes.Vehicle.isTurretMarkedForDetachment (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_PROPERTY → AvatarInputHandler.control_modes.Vehicle.isWheeledTech (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_PROPERTY → AvatarInputHandler.control_modes.Vehicle.label (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_PROPERTY → AvatarInputHandler.control_modes.Vehicle.maxHealth (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_PROPERTY → AvatarInputHandler.control_modes.Vehicle.quickShellChangerIsActive (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_PROPERTY → AvatarInputHandler.control_modes.Vehicle.speedInfo (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_PROPERTY → AvatarInputHandler.control_modes.Vehicle.twinGunIndexes (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_PROPERTY → AvatarInputHandler.control_modes.Vehicle.typeCompDescr (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_PROPERTY → AvatarInputHandler.control_modes.Vehicle.wheelsScrollFilters (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_PROPERTY → AvatarInputHandler.control_modes.Vehicle.wheelsScrollSmoothed (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_PROPERTY → AvatarInputHandler.control_modes.Vehicle.wheelsSteeringFilters (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle — DECLARES_PROPERTY → AvatarInputHandler.control_modes.Vehicle.wheelsSteeringSmoothed (Runtime property descriptor)
- AvatarInputHandler.control_modes.Vehicle — INHERITS → BigWorld.Entity (Runtime class __bases__)
- AvatarInputHandler.control_modes.Vehicle — INHERITS → cgf_script.entity_dyn_components.BWEntitiyComponentTracker (Runtime class __bases__)
- AvatarInputHandler.control_modes.Vehicle — INHERITS → vehicle_systems.entity_components.battle_abilities_component.BattleAbilitiesComponent (Runtime class __bases__)
- AvatarInputHandler.control_modes.VideoCameraControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.VideoCameraControlMode._createCamera (Runtime class dictionary)
- AvatarInputHandler.control_modes.VideoCameraControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.VideoCameraControlMode.enable (Runtime class dictionary)
- AvatarInputHandler.control_modes.VideoCameraControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.VideoCameraControlMode.getDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.control_modes.VideoCameraControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.VideoCameraControlMode.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.control_modes.VideoCameraControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.VideoCameraControlMode.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.control_modes.VideoCameraControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.VideoCameraControlMode.isSelfVehicle (Runtime class dictionary)
- AvatarInputHandler.control_modes.VideoCameraControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.VideoCameraControlMode.onPostmortemActivation (Runtime class dictionary)
- AvatarInputHandler.control_modes.VideoCameraControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.VideoCameraControlMode.setForcedGuiControlMode (Runtime class dictionary)
- AvatarInputHandler.control_modes.VideoCameraControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.VideoCameraControlMode.teleport (Runtime class dictionary)
- AvatarInputHandler.control_modes.VideoCameraControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes.VideoCameraControlMode.teleportByName (Runtime class dictionary)
- AvatarInputHandler.control_modes.VideoCameraControlMode — INHERITS → AvatarInputHandler.control_modes._GunControlMode (Runtime class __bases__)
- AvatarInputHandler.control_modes._GunControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes._GunControlMode._handleShootCmd (Runtime class dictionary)
- AvatarInputHandler.control_modes._GunControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes._GunControlMode.create (Runtime class dictionary)
- AvatarInputHandler.control_modes._GunControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes._GunControlMode.destroy (Runtime class dictionary)
- AvatarInputHandler.control_modes._GunControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes._GunControlMode.disable (Runtime class dictionary)
- AvatarInputHandler.control_modes._GunControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes._GunControlMode.enable (Runtime class dictionary)
- AvatarInputHandler.control_modes._GunControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes._GunControlMode.getAimingMode (Runtime class dictionary)
- AvatarInputHandler.control_modes._GunControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes._GunControlMode.getDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.control_modes._GunControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes._GunControlMode.onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.control_modes._GunControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes._GunControlMode.prerequisites (Runtime class dictionary)
- AvatarInputHandler.control_modes._GunControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes._GunControlMode.resetAimingMode (Runtime class dictionary)
- AvatarInputHandler.control_modes._GunControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes._GunControlMode.setAimingMode (Runtime class dictionary)
- AvatarInputHandler.control_modes._GunControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes._GunControlMode.setGunMarkerFlag (Runtime class dictionary)
- AvatarInputHandler.control_modes._GunControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes._GunControlMode.updateGunMarker (Runtime class dictionary)
- AvatarInputHandler.control_modes._GunControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes._GunControlMode.updateShootingStatus (Runtime class dictionary)
- AvatarInputHandler.control_modes._GunControlMode — DECLARES_PROPERTY → AvatarInputHandler.control_modes._GunControlMode.aimingMode (Runtime property descriptor)
- AvatarInputHandler.control_modes._GunControlMode — DECLARES_PROPERTY → AvatarInputHandler.control_modes._GunControlMode.camera (Runtime property descriptor)
- AvatarInputHandler.control_modes._GunControlMode — DECLARES_PROPERTY → AvatarInputHandler.control_modes._GunControlMode.curVehicleID (Runtime property descriptor)
- AvatarInputHandler.control_modes._GunControlMode — DECLARES_PROPERTY → AvatarInputHandler.control_modes._GunControlMode.currentMode (Runtime property descriptor)
- AvatarInputHandler.control_modes._GunControlMode — DECLARES_PROPERTY → AvatarInputHandler.control_modes._GunControlMode.isEnabled (Runtime property descriptor)
- AvatarInputHandler.control_modes._GunControlMode — INHERITS → AvatarInputHandler.control_modes.IControlMode (Runtime class __bases__)
- AvatarInputHandler.control_modes._MouseVehicleRotator — DECLARES_METHOD → AvatarInputHandler.control_modes._MouseVehicleRotator._MouseVehicleRotator__cbActivity (Runtime class dictionary)
- AvatarInputHandler.control_modes._MouseVehicleRotator — DECLARES_METHOD → AvatarInputHandler.control_modes._MouseVehicleRotator.destroy (Runtime class dictionary)
- AvatarInputHandler.control_modes._MouseVehicleRotator — DECLARES_METHOD → AvatarInputHandler.control_modes._MouseVehicleRotator.handleMouse (Runtime class dictionary)
- AvatarInputHandler.control_modes._MouseVehicleRotator — DECLARES_METHOD → AvatarInputHandler.control_modes._MouseVehicleRotator.unforceRotation (Runtime class dictionary)
- AvatarInputHandler.control_modes._MouseVehicleRotator — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.control_modes._PostmortemSwitchType — INHERITS → enum.Enum (Runtime class __bases__)
- AvatarInputHandler.control_modes._TrajectoryControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes._TrajectoryControlMode._TrajectoryControlMode__delTrajectoryDrawer (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes._TrajectoryControlMode._TrajectoryControlMode__getShotIndicatorState (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes._TrajectoryControlMode._TrajectoryControlMode__initTrajectoryDrawer (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes._TrajectoryControlMode._TrajectoryControlMode__needSPGIndicatorUpdate (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes._TrajectoryControlMode._TrajectoryControlMode__onGunShotChanged (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes._TrajectoryControlMode._TrajectoryControlMode__onInterpolationStart (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes._TrajectoryControlMode._TrajectoryControlMode__onInterpolationStop (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes._TrajectoryControlMode._TrajectoryControlMode__switchToNextControlMode (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes._TrajectoryControlMode._TrajectoryControlMode__updateIgnoredVehicleIDs (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes._TrajectoryControlMode._TrajectoryControlMode__updateTrajectoryData (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes._TrajectoryControlMode._TrajectoryControlMode__updateTrajectoryDrawer (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes._TrajectoryControlMode.create (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes._TrajectoryControlMode.destroy (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes._TrajectoryControlMode.disable (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes._TrajectoryControlMode.enable (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes._TrajectoryControlMode.getCamDist (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes._TrajectoryControlMode.getCamDistRange (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes._TrajectoryControlMode.getCamDistRatio (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes._TrajectoryControlMode.getScaleParams (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes._TrajectoryControlMode.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes._TrajectoryControlMode.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes._TrajectoryControlMode.isManualBind (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes._TrajectoryControlMode.onChangeControlModeByScroll (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes._TrajectoryControlMode.onMinimapClicked (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes._TrajectoryControlMode.resetGunMarkers (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes._TrajectoryControlMode.setGUIVisible (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode — DECLARES_METHOD → AvatarInputHandler.control_modes._TrajectoryControlMode.setObservedVehicle (Runtime class dictionary)
- AvatarInputHandler.control_modes._TrajectoryControlMode — INHERITS → AvatarInputHandler.control_modes._GunControlMode (Runtime class __bases__)
- AvatarInputHandler.control_modes.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.control_modes — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- AvatarInputHandler.control_modes — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- AvatarInputHandler.control_modes — IMPORTS → AvatarInputHandler.AimingSystems (Runtime module namespace reference)
- AvatarInputHandler.control_modes — IMPORTS → AvatarInputHandler.DynamicCameras.ArcadeCamera (Runtime module namespace reference)
- AvatarInputHandler.control_modes — IMPORTS → AvatarInputHandler.DynamicCameras.ArtyCamera (Runtime module namespace reference)
- AvatarInputHandler.control_modes — IMPORTS → AvatarInputHandler.DynamicCameras.DualGunCamera (Runtime module namespace reference)
- AvatarInputHandler.control_modes — IMPORTS → AvatarInputHandler.DynamicCameras.SniperCamera (Runtime module namespace reference)
- AvatarInputHandler.control_modes — IMPORTS → AvatarInputHandler.DynamicCameras.StrategicCamera (Runtime module namespace reference)
- AvatarInputHandler.control_modes — IMPORTS → AvatarInputHandler.DynamicCameras.twin_gun_camera (Runtime module namespace reference)
- AvatarInputHandler.control_modes — IMPORTS → AvatarInputHandler.VideoCamera (Runtime module namespace reference)
- AvatarInputHandler.control_modes — IMPORTS → AvatarInputHandler.aih_global_binding (Runtime module namespace reference)
- AvatarInputHandler.control_modes — IMPORTS → AvatarInputHandler.cameras (Runtime module namespace reference)
- AvatarInputHandler.control_modes — IMPORTS → AvatarInputHandler.gun_marker_ctrl (Runtime module namespace reference)
- AvatarInputHandler.control_modes — IMPORTS → BattleReplay (Runtime module namespace reference)
- AvatarInputHandler.control_modes — IMPORTS → BigWorld (Runtime module namespace reference)
- AvatarInputHandler.control_modes — IMPORTS → CommandMapping (Runtime module namespace reference)
- AvatarInputHandler.control_modes — IMPORTS → GUI (Runtime module namespace reference)
- AvatarInputHandler.control_modes — IMPORTS → Keys (Runtime module namespace reference)
- AvatarInputHandler.control_modes — IMPORTS → Math (Runtime module namespace reference)
- AvatarInputHandler.control_modes — IMPORTS → ResMgr (Runtime module namespace reference)
- AvatarInputHandler.control_modes — IMPORTS → SoundGroups (Runtime module namespace reference)
- AvatarInputHandler.control_modes — IMPORTS → TriggersManager (Runtime module namespace reference)
- AvatarInputHandler.control_modes — IMPORTS → constants (Runtime module namespace reference)
- AvatarInputHandler.control_modes — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- AvatarInputHandler.control_modes — IMPORTS → gui.battle_control.vehicle_getter (Runtime module namespace reference)
- AvatarInputHandler.control_modes — IMPORTS → gui.shared.events (Runtime module namespace reference)
- AvatarInputHandler.control_modes — IMPORTS → helpers.dependency (Runtime module namespace reference)
- AvatarInputHandler.control_modes — IMPORTS → helpers.uniprof (Runtime module namespace reference)
- AvatarInputHandler.control_modes — IMPORTS → items._xml (Runtime module namespace reference)
- AvatarInputHandler.control_modes — IMPORTS → logging (Runtime module namespace reference)
- AvatarInputHandler.control_modes — IMPORTS → math_utils (Runtime module namespace reference)
- AvatarInputHandler.control_modes — IMPORTS → time (Runtime module namespace reference)
- AvatarInputHandler.control_modes — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:58Z | runtime_introspection | Read-only REPL inventory: 624 symbols and 639 relationships.
