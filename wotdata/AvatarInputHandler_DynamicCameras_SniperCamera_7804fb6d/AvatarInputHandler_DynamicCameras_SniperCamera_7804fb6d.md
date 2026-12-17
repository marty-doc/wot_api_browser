# AvatarInputHandler.DynamicCameras.SniperCamera runtime API

- Module: AvatarInputHandler.DynamicCameras.SniperCamera
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:48:07Z
- Symbols: 281
- Resources: 0

## Runtime symbols

### AvatarInputHandler.DynamicCameras.SniperCamera

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "AccelerationSmoother", 
    "AccountSettings", 
    "AimingSystems", 
    "BattleReplay", 
    "BigWorld", 
    "CONTROLS", 
    "CallbackDataNames", 
    "CallbackDelayer", 
    "CameraDynamicConfig", 
    "CameraWithSettings", 
    "FovExtended", 
    "GUI", 
    "ImpulseReason", 
    "LOG_DEBUG", 
    "LOG_WARNING", 
    "Matrix", 
    "Settings", 
    "SniperAimingSystem", 
    "SniperAimingSystemRemote", 
    "SniperCamera", 
    "Vector2", 
    "Vector3", 
    "_logger", 
    "absolute_import", 
    "aih_global_binding", 
    "calcYawPitchDelta", 
    "cameras", 
    "constants", 
    "createCrosshairMatrix", 
    "createOscillatorFromSection", 
    "division", 
    "getCameraAsSettingsHolder", 
    "logging", 
    "math", 
    "math_utils", 
    "range", 
    "readFloat", 
    "readVec3"
  ]
}

### AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_AccelerationSmoother__setMaxAllowedAcc", 
    "acceleration", 
    "hasChangedDirection", 
    "maxAllowedAcceleration", 
    "reset", 
    "timeLapsed", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother._AccelerationSmoother__setMaxAllowedAcc

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/__init__.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother.acceleration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother"
}

### AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother.hasChangedDirection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother"
}

### AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother.maxAllowedAcceleration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother"
}

### AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/__init__.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother.timeLapsed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother"
}

### AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother.update

- Kind: method
- Signature: (self, vehicle, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "deltaTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/__init__.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings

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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.CONTROLS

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

### AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDataNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "APPLY_ZOOM", 
    "BW_CHAT2_REPLAY_ACTION_RECEIVED_CALLBACK", 
    "CLIENT_VEHICLE_STATE_GROUP", 
    "DYN_SQUAD_ACCEPT_ACTION_NAME", 
    "DYN_SQUAD_REJECT_ACTION_NAME", 
    "DYN_SQUAD_SEND_ACTION_NAME", 
    "GUN_DAMAGE_SOUND", 
    "HIDE_AUTO_AIM_MARKER", 
    "HIDE_BATTLE_HINT", 
    "HINT_CLOSE", 
    "HINT_COMPLETE", 
    "HINT_HIDE", 
    "HINT_ONHIDED", 
    "HINT_SHOW", 
    "MT_CONFIG_CALLBACK", 
    "ON_TARGET_VEHICLE_CHANGED", 
    "SHOW_AUTO_AIM_MARKER", 
    "SHOW_BATTLE_HINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer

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

### AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer", 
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

### AvatarInputHandler.DynamicCameras.SniperCamera.CameraDynamicConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "REASONS_AS_STR", 
    "_CameraDynamicConfig__readReasonProjection", 
    "adjustImpulse", 
    "readImpulsesConfig"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### AvatarInputHandler.DynamicCameras.SniperCamera.CameraDynamicConfig._CameraDynamicConfig__readReasonProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CameraDynamicConfig", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "projectionName", 
      "rootDataSec", 
      "asMinMax"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/__init__.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.CameraDynamicConfig.adjustImpulse

- Kind: method
- Signature: (self, impulse, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CameraDynamicConfig", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "impulse", 
      "reason"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/__init__.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.CameraDynamicConfig.readImpulsesConfig

- Kind: method
- Signature: (self, rootDataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CameraDynamicConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rootDataSec"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/__init__.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_CameraWithSettings__baseConfigs", 
    "_CameraWithSettings__configs", 
    "_CameraWithSettings__userConfigs", 
    "_applyMouseSensitivityFromAccount", 
    "_baseCfg", 
    "_cfg", 
    "_getConfigsKey", 
    "_getMouseSensitivitySettingKey", 
    "_handleSettingsChange", 
    "_makeCfg", 
    "_readBaseCfg", 
    "_readConfigs", 
    "_readUserCfg", 
    "_reloadConfigs", 
    "_updateSettingsFromServer", 
    "_userCfg", 
    "create", 
    "destroy", 
    "getConfigValue", 
    "getUserConfigValue", 
    "setUserConfigValue", 
    "settingsCore"
  ], 
  "bases": [
    "AvatarInputHandler.cameras.ICamera"
  ]
}

### AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._applyMouseSensitivityFromAccount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/__init__.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._baseCfg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._cfg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._getConfigsKey

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/__init__.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._getMouseSensitivitySettingKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/__init__.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._handleSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/__init__.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._makeCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/__init__.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._readBaseCfg

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataSec"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/__init__.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._readConfigs

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataSec"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/__init__.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._readUserCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/__init__.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._reloadConfigs

- Kind: method
- Signature: (self, dataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/__init__.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._updateSettingsFromServer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/__init__.py", 
    "first_line": 298, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._userCfg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings.create

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/__init__.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/__init__.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings.getConfigValue

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/__init__.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings.getUserConfigValue

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/__init__.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings.setUserConfigValue

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/__init__.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_FovExtended__getActualDefaultVerticalFov", 
    "_FovExtended__instance", 
    "_FovExtended__setEnabled", 
    "_FovExtended__setHorizontalFov", 
    "actualDefaultVerticalFov", 
    "arNormal", 
    "arWide", 
    "calculateVerticalFov", 
    "clampFov", 
    "enabled", 
    "getFovAbsoluteValue", 
    "horizontalFov", 
    "instance", 
    "refreshFov", 
    "resetFov", 
    "setFovByAbsoluteValue", 
    "setFovByMultiplier"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended._FovExtended__getActualDefaultVerticalFov

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/cameras.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended._FovExtended__setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/cameras.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended._FovExtended__setHorizontalFov

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/cameras.py", 
    "first_line": 443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended.actualDefaultVerticalFov

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended"
}

### AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended.calculateVerticalFov

- Kind: method
- Signature: (horizontalFovValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "horizontalFovValue"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/cameras.py", 
    "first_line": 413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended.clampFov

- Kind: method
- Signature: (fov)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "fov"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/cameras.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended.enabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended"
}

### AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended.getFovAbsoluteValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/cameras.py", 
    "first_line": 505, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended.horizontalFov

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended"
}

### AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended.instance

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/cameras.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended.refreshFov

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/cameras.py", 
    "first_line": 510, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended.resetFov

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/cameras.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended.setFovByAbsoluteValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "horizontalFov", 
      "rampTime"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/cameras.py", 
    "first_line": 501, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended.setFovByMultiplier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "multiplier", 
      "rampTime"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/cameras.py", 
    "first_line": 485, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.ImpulseReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "COLLISION", 
    "HE_EXPLOSION", 
    "ME_HIT", 
    "MY_SHOT", 
    "OTHER_SHOT", 
    "PROJECTILE_HIT", 
    "SPLASH", 
    "VEHICLE_EXPLOSION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.DynamicCameras.SniperCamera.LOG_DEBUG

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

### AvatarInputHandler.DynamicCameras.SniperCamera.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "applyPoint", 
    "applyToAxis", 
    "applyToOrigin", 
    "applyV4Point", 
    "applyVector", 
    "determinant", 
    "get", 
    "getElement", 
    "invert", 
    "invertOrthonormal", 
    "isMirrored", 
    "lookAt", 
    "orthogonalProjection", 
    "perspectiveProjection", 
    "pitch", 
    "postMultiply", 
    "preMultiply", 
    "roll", 
    "scale", 
    "set", 
    "setElement", 
    "setIdentity", 
    "setRotateX", 
    "setRotateY", 
    "setRotateYPR", 
    "setRotateZ", 
    "setScale", 
    "setTranslate", 
    "setZero", 
    "translation", 
    "yaw"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.applyPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3\n\nThis method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.applyToAxis

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyToAxis(self: Math.Matrix, arg0: int) -> Vector3

This method returns the axis represented by column n in the matrix.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyToAxis(self: Math.Matrix, arg0: int) -> Vector3\n\nThis method returns the axis represented by column n in the matrix.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.applyToOrigin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyToOrigin(self: Math.Matrix) -> Vector3

This method returns the translation of the matrix.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyToOrigin(self: Math.Matrix) -> Vector3\n\nThis method returns the translation of the matrix.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.applyV4Point

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4

This method transforms the passed in Vector4 by the matrix.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4\n\nThis method transforms the passed in Vector4 by the matrix.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.applyVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3\n\nThis method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.determinant

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

get(self: Math.Matrix, arg0: int, arg1: int) -> float


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "get(self: Math.Matrix, arg0: int, arg1: int) -> float\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.getElement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getElement(self: Math.Matrix, arg0: int, arg1: int) -> float

This method sets the element at column, row to the third parameter.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getElement(self: Math.Matrix, arg0: int, arg1: int) -> float\n\nThis method sets the element at column, row to the third parameter.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.invert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invert(self: Math.Matrix) -> bool

This method sets the matrix to the inverse of itself.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "invert(self: Math.Matrix) -> bool\n\nThis method sets the matrix to the inverse of itself.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.invertOrthonormal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invertOrthonormal(self: Math.Matrix) -> None

This method sets the orthonormal matrix to the inverse of itself.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "invertOrthonormal(self: Math.Matrix) -> None\n\nThis method sets the orthonormal matrix to the inverse of itself.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.isMirrored

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.lookAt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None

This method sets the matrix to a look-at matrix, useful as a view matrix.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None\n\nThis method sets the matrix to a look-at matrix, useful as a view matrix.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.orthogonalProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to an orthogonal projection matrix.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None\n\nThis method sets the matrix to an orthogonal projection matrix.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.perspectiveProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to a perspective projection matrix.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None\n\nThis method sets the matrix to a perspective projection matrix.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.postMultiply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the passed in matrix by the existing one.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None\n\nThis method multiplies the passed in matrix by the existing one.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.preMultiply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the existing matrix by the passed in one.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None\n\nThis method multiplies the existing matrix by the passed in one.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.roll

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method sets the matrix from a MatrixProvider.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None\n\nThis method sets the matrix from a MatrixProvider.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.setElement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None

This method sets the element at column, row to the third parameter.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None\n\nThis method sets the element at column, row to the third parameter.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.setIdentity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setIdentity(self: Math.Matrix) -> None

This method sets the matrix to the identity matrix.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setIdentity(self: Math.Matrix) -> None\n\nThis method sets the matrix to the identity matrix.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.setRotateX

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateX(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the X axis.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateX(self: Math.Matrix, arg0: float) -> None\n\nThis method sets the matrix to a rotation matrix around the X axis.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.setRotateY

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateY(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Y axis.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateY(self: Math.Matrix, arg0: float) -> None\n\nThis method sets the matrix to a rotation matrix around the Y axis.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.setRotateYPR

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a rotation matrix given yaw, pitch and roll.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None\n\nThis method sets the matrix to a rotation matrix given yaw, pitch and roll.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.setRotateZ

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateZ(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Z axis.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateZ(self: Math.Matrix, arg0: float) -> None\n\nThis method sets the matrix to a rotation matrix around the Z axis.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.setScale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setScale(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a scaling matrix.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setScale(self: Math.Matrix, arg0: Vector3) -> None\n\nThis method sets the matrix to a scaling matrix.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.setTranslate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setTranslate(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a translation matrix.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setTranslate(self: Math.Matrix, arg0: Vector3) -> None\n\nThis method sets the matrix to a translation matrix.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.setZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setZero(self: Math.Matrix) -> None

This method sets the matrix to all zeroes.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setZero(self: Math.Matrix) -> None\n\nThis method sets the matrix to all zeroes.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.translation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "destroy", 
    "disable", 
    "enable", 
    "enableAutoRotation", 
    "enableHorizontalStabilizerRuntime", 
    "focusOnPos", 
    "forceFullStabilization", 
    "getDesiredShotPoint", 
    "getHullLockSetting", 
    "getShotPoint", 
    "getStabilizerSettings", 
    "getZoom", 
    "gunPitch", 
    "handleMovement", 
    "hullLockSetting", 
    "onSiegeStateChanged", 
    "overrideZoom", 
    "resetIdealDirection", 
    "setHullLockSetting", 
    "setStabilizerSettings", 
    "turretYaw", 
    "update"
  ], 
  "bases": [
    "BigWorld.IAimingSystem"
  ]
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.destroy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

destroy(self: BigWorld.SniperAimingSystem) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "destroy(self: BigWorld.SniperAimingSystem) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.disable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

disable(self: BigWorld.SniperAimingSystem) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "disable(self: BigWorld.SniperAimingSystem) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.enable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

enable(self: BigWorld.SniperAimingSystem, target: Vector3, cb: BW::ScriptObject = None) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "enable(self: BigWorld.SniperAimingSystem, target: Vector3, cb: BW::ScriptObject = None) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.enableAutoRotation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

enableAutoRotation(self: BigWorld.SniperAimingSystem, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "enableAutoRotation(self: BigWorld.SniperAimingSystem, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.enableHorizontalStabilizerRuntime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

enableHorizontalStabilizerRuntime(self: BigWorld.SniperAimingSystem, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "enableHorizontalStabilizerRuntime(self: BigWorld.SniperAimingSystem, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.focusOnPos

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

focusOnPos(self: BigWorld.SniperAimingSystem, arg0: Vector3) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "focusOnPos(self: BigWorld.SniperAimingSystem, arg0: Vector3) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.forceFullStabilization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

forceFullStabilization(self: BigWorld.SniperAimingSystem, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "forceFullStabilization(self: BigWorld.SniperAimingSystem, arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.getDesiredShotPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getDesiredShotPoint(self: BigWorld.SniperAimingSystem) -> Optional[Vector3]


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getDesiredShotPoint(self: BigWorld.SniperAimingSystem) -> Optional[Vector3]\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.getHullLockSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getHullLockSetting() -> bool


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getHullLockSetting() -> bool\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.getShotPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getShotPoint(self: BigWorld.SniperAimingSystem) -> Optional[Vector3]


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getShotPoint(self: BigWorld.SniperAimingSystem) -> Optional[Vector3]\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.getStabilizerSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getStabilizerSettings() -> Tuple[bool, bool]


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getStabilizerSettings() -> Tuple[bool, bool]\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.getZoom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getZoom(self: BigWorld.SniperAimingSystem) -> Optional[float]


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getZoom(self: BigWorld.SniperAimingSystem) -> Optional[float]\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.gunPitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem"
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.handleMovement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

handleMovement(self: BigWorld.SniperAimingSystem, arg0: float, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "handleMovement(self: BigWorld.SniperAimingSystem, arg0: float, arg1: float) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.onSiegeStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

onSiegeStateChanged(self: BigWorld.SniperAimingSystem, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "onSiegeStateChanged(self: BigWorld.SniperAimingSystem, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.overrideZoom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

overrideZoom(self: BigWorld.SniperAimingSystem, arg0: float) -> Optional[float]


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "overrideZoom(self: BigWorld.SniperAimingSystem, arg0: float) -> Optional[float]\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.resetIdealDirection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

resetIdealDirection(self: BigWorld.SniperAimingSystem) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "resetIdealDirection(self: BigWorld.SniperAimingSystem) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.setHullLockSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setHullLockSetting(arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setHullLockSetting(arg0: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.setStabilizerSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setStabilizerSettings(arg0: bool, arg1: bool) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "setStabilizerSettings(arg0: bool, arg1: bool) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.turretYaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem"
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

update(self: BigWorld.SniperAimingSystem, arg0: float) -> float


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "update(self: BigWorld.SniperAimingSystem, arg0: float) -> float\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystemRemote

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "disable", 
    "enable", 
    "handleMovement", 
    "overrideZoom", 
    "update"
  ], 
  "bases": [
    "BigWorld.SniperAimingSystem"
  ]
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystemRemote.disable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

disable(self: BigWorld.SniperAimingSystemRemote) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystemRemote", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "disable(self: BigWorld.SniperAimingSystemRemote) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystemRemote.enable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

enable(self: BigWorld.SniperAimingSystemRemote, arg0: Vector3, arg1: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystemRemote", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "enable(self: BigWorld.SniperAimingSystemRemote, arg0: Vector3, arg1: BW::ScriptObject) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystemRemote.handleMovement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

handleMovement(self: BigWorld.SniperAimingSystemRemote, arg0: float, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystemRemote", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "handleMovement(self: BigWorld.SniperAimingSystemRemote, arg0: float, arg1: float) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystemRemote.overrideZoom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

overrideZoom(self: BigWorld.SniperAimingSystemRemote, arg0: float) -> Optional[float]


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystemRemote", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "overrideZoom(self: BigWorld.SniperAimingSystemRemote, arg0: float) -> Optional[float]\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystemRemote.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

update(self: BigWorld.SniperAimingSystemRemote, arg0: float) -> float


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystemRemote", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "update(self: BigWorld.SniperAimingSystemRemote, arg0: float) -> float\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "_DEFAULT_CLIP_PLANE_SCALE", 
    "_DEFAULT_FOV", 
    "_DEFAULT_MAX_ACCELERATION_DURATION", 
    "_DYNAMIC_ENABLED", 
    "_FILTER_LENGTH", 
    "_MIN_REL_SPEED_ACC_SMOOTHING", 
    "_SNIPER_ZOOM_LEVEL", 
    "_SniperCamera__aimOffset", 
    "_SniperCamera__applyNoiseImpulse", 
    "_SniperCamera__applySerializedZoom", 
    "_SniperCamera__applyZoom", 
    "_SniperCamera__calcAimOffset", 
    "_SniperCamera__calcCurOscillatorAcceleration", 
    "_SniperCamera__cameraUpdate", 
    "_SniperCamera__getZooms", 
    "_SniperCamera__isPositionUnderwater", 
    "_SniperCamera__rotateAndZoom", 
    "_SniperCamera__setupCamera", 
    "_SniperCamera__setupZoom", 
    "_SniperCamera__showVehicle", 
    "_SniperCamera__updateCrosshairMatrix", 
    "_SniperCamera__updateOscillators", 
    "_SniperCamera__updateZoom", 
    "_SniperCamera__waitVehicle", 
    "_SniperCamera__zoomFactor", 
    "_aimingSystemClass", 
    "_getConfigsKey", 
    "_getMouseSensitivitySettingKey", 
    "_handleSettingsChange", 
    "_makeCfg", 
    "_readBaseCfg", 
    "_readConfigs", 
    "_readUserCfg", 
    "_updateSettingsFromServer", 
    "aimingSystem", 
    "applyDistantImpulse", 
    "applyImpulse", 
    "camera", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "enableDynamicCamera", 
    "isCameraDynamic", 
    "onRecreateDevice", 
    "reload", 
    "setMaxZoom", 
    "setSniperZoomSettings", 
    "update", 
    "writeUserPreferences"
  ], 
  "bases": [
    "AvatarInputHandler.DynamicCameras.CameraWithSettings", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__applyNoiseImpulse

- Kind: method
- Signature: (self, noiseMagnitude)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "noiseMagnitude"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__applySerializedZoom

- Kind: method
- Signature: (self, zoomFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "zoomFactor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__applyZoom

- Kind: method
- Signature: (self, zoomFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "zoomFactor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__calcAimOffset

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "aimLocalTransform"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 467, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__calcCurOscillatorAcceleration

- Kind: method
- Signature: (self, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "deltaTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 481, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__cameraUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "allowModeChange"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__getZooms

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__isPositionUnderwater

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "position"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 564, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__rotateAndZoom

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera", 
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
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__setupCamera

- Kind: method
- Signature: (self, targetPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetPos"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__setupZoom

- Kind: method
- Signature: (self, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dz"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__showVehicle

- Kind: method
- Signature: (self, show)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "show"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__updateCrosshairMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__updateOscillators

- Kind: method
- Signature: (self, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "deltaTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__updateZoom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__waitVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._aimingSystemClass

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._getConfigsKey

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._getMouseSensitivitySettingKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._handleSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._makeCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 658, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._readBaseCfg

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataSec"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 626, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._readConfigs

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataSec"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 580, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._readUserCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 636, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._updateSettingsFromServer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 692, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.aimingSystem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.applyDistantImpulse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "position", 
      "impulseValue", 
      "reason"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.applyImpulse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "position", 
      "impulse", 
      "reason"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.camera

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onChangeControlMode"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.enable

- Kind: method
- Signature: (self, targetPos, saveZoom)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetPos", 
      "saveZoom"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.enableDynamicCamera

- Kind: method
- Signature: (enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "enable"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.isCameraDynamic

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.onRecreateDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 569, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.setMaxZoom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.setSniperZoomSettings

- Kind: method
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "dx", 
      "dy", 
      "dz", 
      "updatedByKeyboard"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.writeUserPreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 678, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector2

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isFinite", 
    "isReference", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "angle(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the unsigned angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector2, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector2, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector2) -> Vector2


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: Math.Vector2) -> Vector2\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: Math.Vector2) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: Math.Vector2) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector2) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: Math.Vector2) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector2) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: Math.Vector2) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector2, arg0: float) -> Vector2

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: Math.Vector2, arg0: float) -> Vector2\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector2, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Vector2, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector2, arg0: Vector2) -> bool


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: Math.Vector2, arg0: Vector2) -> bool\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "signedAngle(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the signed angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector2) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: Math.Vector2) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isFinite", 
    "isReference", 
    "isZero", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "pitch", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y", 
    "yaw", 
    "z"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "angle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the unsigned angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: Math.Vector3) -> Vector3\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: Math.Vector3) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: Math.Vector3) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.isZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isZero(self: Math.Vector3) -> bool


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isZero(self: Math.Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: Math.Vector3) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector3) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: Math.Vector3) -> None\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: Math.Vector3, arg0: float) -> Vector3\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Vector3, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector3, arg0: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: Math.Vector3, arg0: Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "signedAngle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the signed angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: Math.Vector3) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.SniperCamera._logger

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

### AvatarInputHandler.DynamicCameras.SniperCamera.calcYawPitchDelta

- Kind: function
- Signature: (cfg, curSense, dx, dy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cfg", 
      "curSense", 
      "dx", 
      "dy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/__init__.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.createCrosshairMatrix

- Kind: function
- Signature: (offsetFromNearPlane)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "offsetFromNearPlane"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/__init__.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.createOscillatorFromSection

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "oscillatorSection", 
      "constraintsAsAngle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.getCameraAsSettingsHolder

- Kind: function
- Signature: (settingsDataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "settingsDataSec"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/SniperCamera.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.range

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### AvatarInputHandler.DynamicCameras.SniperCamera.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slce"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.range"
}

### AvatarInputHandler.DynamicCameras.SniperCamera.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.range"
}

### AvatarInputHandler.DynamicCameras.SniperCamera.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.SniperCamera.range"
}

### AvatarInputHandler.DynamicCameras.SniperCamera.readFloat

- Kind: function
- Signature: (dataSec, name, minVal, maxVal, defaultVal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "dataSec", 
      "name", 
      "minVal", 
      "maxVal", 
      "defaultVal"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/cameras.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.SniperCamera.readVec3

- Kind: function
- Signature: (dataSec, name, minVal, maxVal, defaultVal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "dataSec", 
      "name", 
      "minVal", 
      "maxVal", 
      "defaultVal"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/cameras.py", 
    "first_line": 204, 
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

- AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother._AccelerationSmoother__setMaxAllowedAcc (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother.reset (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother.acceleration (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother.hasChangedDirection (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother.maxAllowedAcceleration (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother.timeLapsed (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccelerationSmoother — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings._getValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings._readSection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings._readUserSection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings._setValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.clearCache (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.clearVersionedRules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.completeVersionedRules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.convert (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getBattleHints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getCounters (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getFavorites (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getFilter (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getFilterDefault (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getFilterDefaults (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getManualData (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getNewbieHints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getNotificationDefault (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getNotifications (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getSettingsDefault (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getUIFlag (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.isCleanPC (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.rebindKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setBattleHints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setCounters (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setFavorites (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setFilter (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setManualData (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setNewbieHints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setNotifications (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setUIFlag (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.SniperCamera.CONTROLS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDataNames — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer.delayCallback (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer.destroy (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer.stopCallback (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.SniperCamera.CameraDynamicConfig — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.CameraDynamicConfig._CameraDynamicConfig__readReasonProjection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.CameraDynamicConfig — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.CameraDynamicConfig.adjustImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.CameraDynamicConfig — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.CameraDynamicConfig.readImpulsesConfig (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.CameraDynamicConfig — INHERITS → __builtin__.dict (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._applyMouseSensitivityFromAccount (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._getConfigsKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._getMouseSensitivitySettingKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._handleSettingsChange (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._makeCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._readBaseCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._readConfigs (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._readUserCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._reloadConfigs (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._updateSettingsFromServer (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings.create (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings.destroy (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings.getConfigValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings.getUserConfigValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings.setUserConfigValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._baseCfg (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._cfg (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings._userCfg (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.CameraWithSettings — INHERITS → AvatarInputHandler.cameras.ICamera (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended._FovExtended__getActualDefaultVerticalFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended._FovExtended__setEnabled (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended._FovExtended__setHorizontalFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended.calculateVerticalFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended.clampFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended.getFovAbsoluteValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended.instance (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended.refreshFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended.resetFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended.setFovByAbsoluteValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended.setFovByMultiplier (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended.actualDefaultVerticalFov (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended.enabled (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended.horizontalFov (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.FovExtended — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.SniperCamera.ImpulseReason — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.applyPoint (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.applyToAxis (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.applyToOrigin (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.applyV4Point (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.applyVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.get (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.getElement (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.invert (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.invertOrthonormal (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.lookAt (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.orthogonalProjection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.perspectiveProjection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.postMultiply (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.preMultiply (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.set (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.setElement (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.setIdentity (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.setRotateX (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.setRotateY (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.setRotateYPR (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.setRotateZ (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.setScale (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.setTranslate (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.setZero (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.determinant (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.isMirrored (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.pitch (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.roll (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.scale (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.translation (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.SniperCamera.Matrix.yaw (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.Matrix — INHERITS → Math.MatrixProvider (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystemRemote — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystemRemote.disable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystemRemote — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystemRemote.enable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystemRemote — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystemRemote.handleMovement (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystemRemote — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystemRemote.overrideZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystemRemote — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystemRemote.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystemRemote — INHERITS → BigWorld.SniperAimingSystem (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.destroy (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.disable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.enable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.enableAutoRotation (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.enableHorizontalStabilizerRuntime (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.focusOnPos (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.forceFullStabilization (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.getDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.getHullLockSetting (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.getShotPoint (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.getStabilizerSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.getZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.handleMovement (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.onSiegeStateChanged (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.overrideZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.resetIdealDirection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.setHullLockSetting (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.setStabilizerSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.gunPitch (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem.turretYaw (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperAimingSystem — INHERITS → BigWorld.IAimingSystem (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__applyNoiseImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__applySerializedZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__applyZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__calcAimOffset (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__calcCurOscillatorAcceleration (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__cameraUpdate (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__getZooms (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__isPositionUnderwater (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__rotateAndZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__setupCamera (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__setupZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__showVehicle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__updateCrosshairMatrix (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__updateOscillators (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__updateZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._SniperCamera__waitVehicle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._aimingSystemClass (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._getConfigsKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._getMouseSensitivitySettingKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._handleSettingsChange (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._makeCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._readBaseCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._readConfigs (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._readUserCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera._updateSettingsFromServer (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.applyDistantImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.applyImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.create (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.destroy (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.disable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.enable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.enableDynamicCamera (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.isCameraDynamic (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.reload (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.setMaxZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.setSniperZoomSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.writeUserPreferences (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.aimingSystem (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera.camera (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera — INHERITS → AvatarInputHandler.DynamicCameras.CameraWithSettings (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.angle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.cross2D (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.distSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.distTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.dot (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.flatDistSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.flatDistTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.getVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.isFinite (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.list (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.normalise (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.scale (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.set (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.setPitchYaw (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.setVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.signedAngle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.tuple (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector2 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.isReference (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector2 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.length (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector2 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.lengthSquared (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector2 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.x (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector2 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.SniperCamera.Vector2.y (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector2 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.angle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.cross2D (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.distSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.distTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.dot (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.flatDistSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.flatDistTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.getVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.isFinite (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.isZero (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.list (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.normalise (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.scale (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.set (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.setPitchYaw (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.setVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.signedAngle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.tuple (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.isReference (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.length (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.lengthSquared (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.pitch (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.x (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.y (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.yaw (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.SniperCamera.Vector3.z (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.Vector3 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.SniperCamera.range — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.range._newrange__getitem_slice (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.range — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.range.count (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.range — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SniperCamera.range.index (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SniperCamera.range — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.SniperCamera.range.start (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.range — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.SniperCamera.range.step (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.range — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.SniperCamera.range.stop (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.SniperCamera.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.SniperCamera — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- AvatarInputHandler.DynamicCameras.SniperCamera — IMPORTS → AvatarInputHandler.AimingSystems (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.SniperCamera — IMPORTS → AvatarInputHandler.aih_global_binding (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.SniperCamera — IMPORTS → AvatarInputHandler.cameras (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.SniperCamera — IMPORTS → BattleReplay (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.SniperCamera — IMPORTS → BigWorld (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.SniperCamera — IMPORTS → GUI (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.SniperCamera — IMPORTS → Settings (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.SniperCamera — IMPORTS → constants (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.SniperCamera — IMPORTS → logging (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.SniperCamera — IMPORTS → math (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.SniperCamera — IMPORTS → math_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:48:07Z | runtime_introspection | Read-only REPL inventory: 281 symbols and 284 relationships.
