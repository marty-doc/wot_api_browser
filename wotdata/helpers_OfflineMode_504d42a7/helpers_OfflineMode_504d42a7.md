# helpers.OfflineMode runtime API

- Module: helpers.OfflineMode
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:20Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### helpers.OfflineMode

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 52, 
  "attribute_names": [
    "BigWorld", 
    "CAMERAS_XML_NAME", 
    "CameraTransform", 
    "FOV_ADJUST", 
    "FOV_MAX", 
    "FOV_MIN", 
    "GUI", 
    "INSTRUCTIONS", 
    "Keys", 
    "MOUSE_TOGGLE_KEYS", 
    "MOVE_SPEED_ADJUST", 
    "MOVE_SPEED_MAX", 
    "MOVE_SPEED_POW", 
    "Math", 
    "ResMgr", 
    "SPACE_LOAD_EPS", 
    "WWISE", 
    "_addCameraTransform", 
    "_clampCameraTransformIdx", 
    "_clearGUI", 
    "_displayGUI", 
    "_loadCameraTransforms", 
    "_logger", 
    "_offlineLoadCheck", 
    "_saveCameraTransforms", 
    "_setCameraTransform", 
    "absolute_import", 
    "adjustFOV", 
    "adjustSpeed", 
    "enabled", 
    "g_cameraTransforms", 
    "g_curCameraTransform", 
    "g_currentMoveRate", 
    "g_gui", 
    "g_offlineModeEnabled", 
    "g_offlineModeSpaceLoaded", 
    "game_mode_emulator", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "isSpaceLoaded", 
    "launch", 
    "logging", 
    "math", 
    "onStartup", 
    "print_function", 
    "sys"
  ]
}

### helpers.OfflineMode.CameraTransform

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "apply", 
    "matrix"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.OfflineMode.CameraTransform.apply

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.OfflineMode.CameraTransform"
}

### helpers.OfflineMode.FOV_ADJUST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### helpers.OfflineMode.FOV_MAX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### helpers.OfflineMode.FOV_MIN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### helpers.OfflineMode.INSTRUCTIONS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.OfflineMode.MOVE_SPEED_ADJUST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### helpers.OfflineMode.MOVE_SPEED_MAX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### helpers.OfflineMode.MOVE_SPEED_POW

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### helpers.OfflineMode.SPACE_LOAD_EPS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### helpers.OfflineMode._addCameraTransform

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.OfflineMode._clampCameraTransformIdx

- Kind: function
- Signature: (val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.OfflineMode._clearGUI

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.OfflineMode._displayGUI

- Kind: function
- Signature: (spaceName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.OfflineMode._loadCameraTransforms

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.OfflineMode._logger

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

### helpers.OfflineMode._offlineLoadCheck

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.OfflineMode._saveCameraTransforms

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.OfflineMode._setCameraTransform

- Kind: function
- Signature: (idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.OfflineMode.adjustFOV

- Kind: function
- Signature: (diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.OfflineMode.adjustSpeed

- Kind: function
- Signature: (diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.OfflineMode.enabled

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.OfflineMode.g_curCameraTransform

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### helpers.OfflineMode.g_currentMoveRate

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### helpers.OfflineMode.g_gui

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### helpers.OfflineMode.g_offlineModeEnabled

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### helpers.OfflineMode.g_offlineModeSpaceLoaded

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### helpers.OfflineMode.handleKeyEvent

- Kind: function
- Signature: (event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.OfflineMode.handleMouseEvent

- Kind: function
- Signature: (event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.OfflineMode.isSpaceLoaded

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.OfflineMode.launch

- Kind: function
- Signature: (spaceName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.OfflineMode.onStartup

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- helpers.OfflineMode.CameraTransform — DECLARES_METHOD → helpers.OfflineMode.CameraTransform.apply (Runtime class dictionary)
- helpers.OfflineMode.CameraTransform — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.OfflineMode — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- helpers.OfflineMode — IMPORTS → BigWorld (Runtime module namespace reference)
- helpers.OfflineMode — IMPORTS → GUI (Runtime module namespace reference)
- helpers.OfflineMode — IMPORTS → Keys (Runtime module namespace reference)
- helpers.OfflineMode — IMPORTS → Math (Runtime module namespace reference)
- helpers.OfflineMode — IMPORTS → ResMgr (Runtime module namespace reference)
- helpers.OfflineMode — IMPORTS → WWISE (Runtime module namespace reference)
- helpers.OfflineMode — IMPORTS → helpers.game_mode_emulator (Runtime module namespace reference)
- helpers.OfflineMode — IMPORTS → logging (Runtime module namespace reference)
- helpers.OfflineMode — IMPORTS → math (Runtime module namespace reference)
- helpers.OfflineMode — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:31:20Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 13 relationships.
