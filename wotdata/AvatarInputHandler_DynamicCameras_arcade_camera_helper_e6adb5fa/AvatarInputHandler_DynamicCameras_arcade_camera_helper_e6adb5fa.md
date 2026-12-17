# AvatarInputHandler.DynamicCameras.arcade_camera_helper runtime API

- Module: AvatarInputHandler.DynamicCameras.arcade_camera_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:48:00Z
- Symbols: 84
- Resources: 0

## Runtime symbols

### AvatarInputHandler.DynamicCameras.arcade_camera_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "CollideAnimatorEasing", 
    "EASING_FUNCTION_MAP", 
    "EScrollDir", 
    "EXPONENTIAL_EASING", 
    "Enum", 
    "ISettingsCore", 
    "LINEAR_EASING", 
    "MinMax", 
    "OverScrollProtector", 
    "SQUARE_EASING", 
    "ZoomState", 
    "ZoomStateSwitcher", 
    "absolute_import", 
    "dependency", 
    "division", 
    "math", 
    "math_utils", 
    "namedtuple", 
    "readAngle", 
    "readEasing", 
    "readFloat", 
    "readInt", 
    "readString", 
    "readVec2", 
    "readZoomState", 
    "time"
  ]
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.CollideAnimatorEasing

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.CollideAnimatorEasing.start

- Kind: method
- Signature: (self, distance, interval)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.CollideAnimatorEasing", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "distance", 
      "interval"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/arcade_camera_helper.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.CollideAnimatorEasing.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.CollideAnimatorEasing", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/arcade_camera_helper.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.CollideAnimatorEasing.update

- Kind: method
- Signature: (self, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.CollideAnimatorEasing", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "deltaTime"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/arcade_camera_helper.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.EScrollDir

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "IN", 
    "OUT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "convertDZ"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.EScrollDir.convertDZ

- Kind: method
- Signature: (dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.EScrollDir", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dz"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/arcade_camera_helper.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.EXPONENTIAL_EASING

- Kind: function
- Signature: (start, end, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "start", 
      "end", 
      "duration"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/math_utils.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.Enum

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

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.Enum", 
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

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore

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

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore", 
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

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore", 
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

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore", 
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

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore", 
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

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore", 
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

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore", 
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

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore", 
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

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore", 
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

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore", 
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

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore", 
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

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore"
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore"
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore", 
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

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore"
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore", 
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

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore", 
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

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore", 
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

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore"
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore", 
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

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore"
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore", 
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

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.LINEAR_EASING

- Kind: function
- Signature: (a, b, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "a", 
      "b", 
      "duration"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/math_utils.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.MinMax

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

MinMax(min, max)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "max", 
    "min"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.MinMax._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.MinMax", 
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

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.MinMax._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new MinMax object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.MinMax", 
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

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.MinMax._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new MinMax object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.MinMax", 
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

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.MinMax.max

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.MinMax"
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.MinMax.min

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.MinMax"
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.OverScrollProtector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_OverScrollProtector__eScrollDirection", 
    "_OverScrollProtector__interval", 
    "_OverScrollProtector__lastScrollTime", 
    "isProtecting", 
    "reset", 
    "start", 
    "updateOnScroll"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.OverScrollProtector.isProtecting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.OverScrollProtector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/arcade_camera_helper.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.OverScrollProtector.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.OverScrollProtector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/arcade_camera_helper.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.OverScrollProtector.start

- Kind: method
- Signature: (self, interval, eScrollDirection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.OverScrollProtector", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "interval", 
      "eScrollDirection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/arcade_camera_helper.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.OverScrollProtector.updateOnScroll

- Kind: method
- Signature: (self, eScrollDirection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.OverScrollProtector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eScrollDirection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/arcade_camera_helper.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.SQUARE_EASING

- Kind: function
- Signature: (a, b, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "a", 
      "b", 
      "duration"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/math_utils.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ZoomState(distRange, scrollSensitivity, sensitivity, angleRangeOnMinDist, angleRangeOnMaxDist, transitionDurationIn, transitionDurationOut, transitionEasingIn, transitionEasingOut, focusRadiusOnMinMaxDist, heightAboveBaseOnMinMaxDist, overScrollProtectOnMax, overScrollProtectOnMin, minLODBiasForTanks, settingsKey)

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "angleRangeOnMaxDist", 
    "angleRangeOnMinDist", 
    "distRange", 
    "focusRadiusOnMinMaxDist", 
    "heightAboveBaseOnMinMaxDist", 
    "minLODBiasForTanks", 
    "overScrollProtectOnMax", 
    "overScrollProtectOnMin", 
    "scrollSensitivity", 
    "sensitivity", 
    "settingsKey", 
    "transitionDurationIn", 
    "transitionDurationOut", 
    "transitionEasingIn", 
    "transitionEasingOut"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState", 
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

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ZoomState object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState", 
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

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ZoomState object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState", 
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

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.angleRangeOnMaxDist

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState"
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.angleRangeOnMinDist

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState"
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.distRange

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState"
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.focusRadiusOnMinMaxDist

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState"
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.heightAboveBaseOnMinMaxDist

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 10

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState"
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.minLODBiasForTanks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 13

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState"
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.overScrollProtectOnMax

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 11

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState"
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.overScrollProtectOnMin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 12

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState"
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.scrollSensitivity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState"
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.sensitivity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState"
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.settingsKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 14

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState"
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.transitionDurationIn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState"
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.transitionDurationOut

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState"
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.transitionEasingIn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState"
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.transitionEasingOut

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState"
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_NONE_INDEX", 
    "_ZoomStateSwitcher__currentZoomState", 
    "_ZoomStateSwitcher__getState", 
    "_ZoomStateSwitcher__index", 
    "_ZoomStateSwitcher__isEnabledBySettings", 
    "_ZoomStateSwitcher__isIndexValid", 
    "_ZoomStateSwitcher__settings", 
    "_ZoomStateSwitcher__zoomStates", 
    "getCurrentState", 
    "getNextState", 
    "getPrevState", 
    "isEmpty", 
    "loadConfig", 
    "reset", 
    "setCurrentState", 
    "switchToState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher._ZoomStateSwitcher__getState

- Kind: method
- Signature: (self, func, startIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "func", 
      "startIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/arcade_camera_helper.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher._ZoomStateSwitcher__isEnabledBySettings

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/arcade_camera_helper.py", 
    "first_line": 240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher._ZoomStateSwitcher__isIndexValid

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/arcade_camera_helper.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher.getCurrentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/arcade_camera_helper.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher.getNextState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/arcade_camera_helper.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher.getPrevState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/arcade_camera_helper.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/arcade_camera_helper.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher.loadConfig

- Kind: method
- Signature: (self, dataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/arcade_camera_helper.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/arcade_camera_helper.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher.setCurrentState

- Kind: method
- Signature: (self, zoomState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "zoomState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/arcade_camera_helper.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher.switchToState

- Kind: method
- Signature: (self, stateName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stateName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/arcade_camera_helper.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.namedtuple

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

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.readAngle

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
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/arcade_camera_helper.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.readEasing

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
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/arcade_camera_helper.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.readFloat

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

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.readInt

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
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.readString

- Kind: function
- Signature: (dataSec, name, defaultVal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "dataSec", 
      "name", 
      "defaultVal"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/cameras.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.readVec2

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
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.arcade_camera_helper.readZoomState

- Kind: function
- Signature: (dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dataSec"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/arcade_camera_helper.py", 
    "first_line": 60, 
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

- AvatarInputHandler.DynamicCameras.arcade_camera_helper.CollideAnimatorEasing — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.arcade_camera_helper.CollideAnimatorEasing.start (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.CollideAnimatorEasing — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.arcade_camera_helper.CollideAnimatorEasing.stop (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.CollideAnimatorEasing — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.arcade_camera_helper.CollideAnimatorEasing.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.CollideAnimatorEasing — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.EScrollDir — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.arcade_camera_helper.EScrollDir.convertDZ (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.EScrollDir — INHERITS → enum.Enum (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.Enum — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.arcade_camera_helper.Enum._convert (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.applySetting (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.applySettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.applyStorages (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.clear (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.clearStorages (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.confirmChanges (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.fini (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.getApplyMethod (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.getSetting (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.init (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.isSettingChanged (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.packSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.previewSetting (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.revertSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.interfaceScale (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.isReady (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.options (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.serverSettings (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore.storages (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.MinMax — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.arcade_camera_helper.MinMax._asdict (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.MinMax — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.arcade_camera_helper.MinMax._make (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.MinMax — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.arcade_camera_helper.MinMax._replace (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.MinMax — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.arcade_camera_helper.MinMax.max (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.MinMax — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.arcade_camera_helper.MinMax.min (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.MinMax — INHERITS → __builtin__.tuple (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.OverScrollProtector — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.arcade_camera_helper.OverScrollProtector.isProtecting (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.OverScrollProtector — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.arcade_camera_helper.OverScrollProtector.reset (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.OverScrollProtector — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.arcade_camera_helper.OverScrollProtector.start (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.OverScrollProtector — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.arcade_camera_helper.OverScrollProtector.updateOnScroll (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.OverScrollProtector — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher._ZoomStateSwitcher__getState (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher._ZoomStateSwitcher__isEnabledBySettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher._ZoomStateSwitcher__isIndexValid (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher.getCurrentState (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher.getNextState (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher.getPrevState (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher.isEmpty (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher.loadConfig (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher.reset (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher.setCurrentState (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher.switchToState (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomStateSwitcher — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState._asdict (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState._make (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState._replace (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.angleRangeOnMaxDist (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.angleRangeOnMinDist (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.distRange (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.focusRadiusOnMinMaxDist (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.heightAboveBaseOnMinMaxDist (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.minLODBiasForTanks (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.overScrollProtectOnMax (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.overScrollProtectOnMin (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.scrollSensitivity (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.sensitivity (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.settingsKey (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.transitionDurationIn (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.transitionDurationOut (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.transitionEasingIn (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState.transitionEasingOut (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper.ZoomState — INHERITS → __builtin__.tuple (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper — IMPORTS → helpers.dependency (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper — IMPORTS → math (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper — IMPORTS → math_utils (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.arcade_camera_helper — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:48:00Z | runtime_introspection | Read-only REPL inventory: 84 symbols and 76 relationships.
