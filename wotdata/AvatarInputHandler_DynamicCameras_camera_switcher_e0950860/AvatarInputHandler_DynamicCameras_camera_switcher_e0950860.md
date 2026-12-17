# AvatarInputHandler.DynamicCameras.camera_switcher runtime API

- Module: AvatarInputHandler.DynamicCameras.camera_switcher
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:48:04Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### AvatarInputHandler.DynamicCameras.camera_switcher

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BigWorld", 
    "CameraSwitcher", 
    "CameraSwitcherCollection", 
    "Enum", 
    "SwitchToPlaces", 
    "SwitchTypes", 
    "TRANSITION_DIST_HYSTERESIS", 
    "absolute_import", 
    "math_utils", 
    "time", 
    "typing"
  ]
}

### AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_CameraSwitcher__clearTimeout", 
    "_CameraSwitcher__hasTimeout", 
    "_CameraSwitcher__intervalToSwitch", 
    "_CameraSwitcher__lastDist", 
    "_CameraSwitcher__lastScrollTime", 
    "_CameraSwitcher__setTimeout", 
    "_CameraSwitcher__switchFromDist", 
    "_CameraSwitcher__switchToName", 
    "_CameraSwitcher__switchToPlaceType", 
    "_CameraSwitcher__switchToPos", 
    "_CameraSwitcher__switchType", 
    "_CameraSwitcher__timeoutCallback", 
    "_CameraSwitcher__timeoutTime", 
    "_CameraSwitcher__transitionValue", 
    "_INTERVAL_TO_SWITCH", 
    "_TIMEOUT_TIME", 
    "clear", 
    "getDistLimitationForSwitch", 
    "getSwitchParams", 
    "needToSwitch"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher._CameraSwitcher__clearTimeout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/camera_switcher.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher._CameraSwitcher__setTimeout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/camera_switcher.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher._CameraSwitcher__switchFromDist

- Kind: method
- Signature: (self, zValue, dist, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "zValue", 
      "dist", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/camera_switcher.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/camera_switcher.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher.getDistLimitationForSwitch

- Kind: method
- Signature: (self, minValue, maxValue, transitionValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "minValue", 
      "maxValue", 
      "transitionValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/camera_switcher.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher.getSwitchParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/camera_switcher.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher.needToSwitch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "zValue", 
      "dist", 
      "minValue", 
      "maxValue", 
      "transitionValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/camera_switcher.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "clear", 
    "getDistLimitationForSwitch", 
    "getSwitchParams", 
    "isEnabled", 
    "needToSwitch", 
    "setIsEnabled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/camera_switcher.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection.getDistLimitationForSwitch

- Kind: method
- Signature: (self, minValue, maxValue, transitionValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "minValue", 
      "maxValue", 
      "transitionValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/camera_switcher.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection.getSwitchParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/camera_switcher.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/camera_switcher.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection.needToSwitch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "zValue", 
      "dist", 
      "minValue", 
      "maxValue", 
      "transitionValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/camera_switcher.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection.setIsEnabled

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isEnabled"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/DynamicCameras/camera_switcher.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarInputHandler.DynamicCameras.camera_switcher.Enum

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

### AvatarInputHandler.DynamicCameras.camera_switcher.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.camera_switcher.Enum", 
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

### AvatarInputHandler.DynamicCameras.camera_switcher.SwitchToPlaces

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

### AvatarInputHandler.DynamicCameras.camera_switcher.SwitchTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "FROM_MAX_DIST", 
    "FROM_MIN_DIST", 
    "FROM_TRANSITION_DIST_AS_MAX", 
    "FROM_TRANSITION_DIST_AS_MIN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### AvatarInputHandler.DynamicCameras.camera_switcher.TRANSITION_DIST_HYSTERESIS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection.clear (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection.getDistLimitationForSwitch (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection.getSwitchParams (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection.isEnabled (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection.needToSwitch (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection.setIsEnabled (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcherCollection — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher._CameraSwitcher__clearTimeout (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher._CameraSwitcher__setTimeout (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher._CameraSwitcher__switchFromDist (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher.clear (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher.getDistLimitationForSwitch (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher.getSwitchParams (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher.needToSwitch (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.camera_switcher.CameraSwitcher — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.camera_switcher.Enum — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.camera_switcher.Enum._convert (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.camera_switcher.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.camera_switcher.SwitchToPlaces — INHERITS → enum.Enum (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.camera_switcher.SwitchTypes — INHERITS → enum.Enum (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.camera_switcher — IMPORTS → BigWorld (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.camera_switcher — IMPORTS → math_utils (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.camera_switcher — IMPORTS → time (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.camera_switcher — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:48:04Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 23 relationships.
