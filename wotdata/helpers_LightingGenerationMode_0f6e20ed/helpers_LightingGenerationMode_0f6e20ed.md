# helpers.LightingGenerationMode runtime API

- Module: helpers.LightingGenerationMode
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:50:38Z
- Symbols: 34
- Resources: 0

## Runtime symbols

### helpers.LightingGenerationMode

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "BigWorld", 
    "CameraTransform", 
    "FOV_ADJUST", 
    "FOV_MAX", 
    "FOV_MIN", 
    "GUI", 
    "Keys", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "MOUSE_TOGGLE_KEYS", 
    "MOVE_SPEED_ADJUST", 
    "MOVE_SPEED_MAX", 
    "MOVE_SPEED_POW", 
    "Math", 
    "PROFILE_CAMERA_TRANSFORMS_XML_NAME", 
    "ResMgr", 
    "SCRIPT_ARG_NAME", 
    "WWISE", 
    "_clampCameraTransformIdx", 
    "_clearGUI", 
    "_close", 
    "_displayGUI", 
    "_loadCameraTransforms", 
    "_offlineLoadCheck", 
    "_setCameraTransform", 
    "_startLightingGeneration", 
    "_tick", 
    "absolute_import", 
    "adjustFOV", 
    "adjustSpeed", 
    "enabled", 
    "g_cameraTransforms", 
    "g_curCameraTransform", 
    "g_currentMoveRate", 
    "g_enableCameraInput", 
    "g_gui", 
    "g_lightGenModeEnabled", 
    "game_mode_emulator", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "launch", 
    "math", 
    "onStartup", 
    "print_function", 
    "sys"
  ]
}

### helpers.LightingGenerationMode.CameraTransform

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "apply", 
    "matrix"
  ], 
  "bases": []
}

### helpers.LightingGenerationMode.CameraTransform.apply

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.LightingGenerationMode.CameraTransform", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/helpers/LightingGenerationMode.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.LightingGenerationMode.FOV_ADJUST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### helpers.LightingGenerationMode.FOV_MAX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### helpers.LightingGenerationMode.FOV_MIN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### helpers.LightingGenerationMode.LOG_DEBUG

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

### helpers.LightingGenerationMode.LOG_ERROR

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
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### helpers.LightingGenerationMode.MOVE_SPEED_ADJUST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### helpers.LightingGenerationMode.MOVE_SPEED_MAX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### helpers.LightingGenerationMode.MOVE_SPEED_POW

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### helpers.LightingGenerationMode.PROFILE_CAMERA_TRANSFORMS_XML_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.LightingGenerationMode.SCRIPT_ARG_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.LightingGenerationMode._clampCameraTransformIdx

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
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/helpers/LightingGenerationMode.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.LightingGenerationMode._clearGUI

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/helpers/LightingGenerationMode.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.LightingGenerationMode._close

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/helpers/LightingGenerationMode.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.LightingGenerationMode._displayGUI

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "text"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/helpers/LightingGenerationMode.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.LightingGenerationMode._loadCameraTransforms

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/helpers/LightingGenerationMode.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.LightingGenerationMode._offlineLoadCheck

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/helpers/LightingGenerationMode.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.LightingGenerationMode._setCameraTransform

- Kind: function
- Signature: (idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "idx"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/helpers/LightingGenerationMode.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.LightingGenerationMode._startLightingGeneration

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/helpers/LightingGenerationMode.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.LightingGenerationMode._tick

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/helpers/LightingGenerationMode.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.LightingGenerationMode.adjustFOV

- Kind: function
- Signature: (diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "diff"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/helpers/LightingGenerationMode.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.LightingGenerationMode.adjustSpeed

- Kind: function
- Signature: (diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "diff"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/helpers/LightingGenerationMode.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.LightingGenerationMode.enabled

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/helpers/LightingGenerationMode.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.LightingGenerationMode.g_curCameraTransform

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### helpers.LightingGenerationMode.g_currentMoveRate

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### helpers.LightingGenerationMode.g_enableCameraInput

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### helpers.LightingGenerationMode.g_gui

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### helpers.LightingGenerationMode.g_lightGenModeEnabled

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### helpers.LightingGenerationMode.handleKeyEvent

- Kind: function
- Signature: (event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "event"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/helpers/LightingGenerationMode.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.LightingGenerationMode.handleMouseEvent

- Kind: function
- Signature: (event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "event"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/helpers/LightingGenerationMode.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.LightingGenerationMode.launch

- Kind: function
- Signature: (spaceName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "spaceName"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/helpers/LightingGenerationMode.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.LightingGenerationMode.onStartup

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/client/helpers/LightingGenerationMode.py", 
    "first_line": 88, 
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

- helpers.LightingGenerationMode.CameraTransform — DECLARES_METHOD → helpers.LightingGenerationMode.CameraTransform.apply (Runtime class dictionary)
- helpers.LightingGenerationMode — IMPORTS → BigWorld (Runtime module namespace reference)
- helpers.LightingGenerationMode — IMPORTS → GUI (Runtime module namespace reference)
- helpers.LightingGenerationMode — IMPORTS → Keys (Runtime module namespace reference)
- helpers.LightingGenerationMode — IMPORTS → Math (Runtime module namespace reference)
- helpers.LightingGenerationMode — IMPORTS → ResMgr (Runtime module namespace reference)
- helpers.LightingGenerationMode — IMPORTS → WWISE (Runtime module namespace reference)
- helpers.LightingGenerationMode — IMPORTS → helpers.game_mode_emulator (Runtime module namespace reference)
- helpers.LightingGenerationMode — IMPORTS → math (Runtime module namespace reference)
- helpers.LightingGenerationMode — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:50:38Z | runtime_introspection | Read-only REPL inventory: 34 symbols and 10 relationships.
