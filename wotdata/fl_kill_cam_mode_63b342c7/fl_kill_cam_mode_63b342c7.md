# fl_kill_cam_mode runtime API

- Module: fl_kill_cam_mode
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:44Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### fl_kill_cam_mode

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "FLLookAtKillerMode", 
    "LookAtKillerMode", 
    "absolute_import"
  ]
}

### fl_kill_cam_mode.FLLookAtKillerMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_canSwitchToAllyVehicle"
  ], 
  "bases": [
    "AvatarInputHandler.kill_cam_modes.LookAtKillerMode"
  ]
}

### fl_kill_cam_mode.FLLookAtKillerMode._canSwitchToAllyVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fl_kill_cam_mode.FLLookAtKillerMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/fl_kill_cam_mode.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fl_kill_cam_mode.LookAtKillerMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_LookAtKillerMode__handleCameraRotation", 
    "_LookAtKillerMode__handleLookAtKillerFlow", 
    "_LookAtKillerMode__startCameraRotation", 
    "_handleModeExecution", 
    "_leaveMode"
  ], 
  "bases": [
    "AvatarInputHandler.kill_cam_modes.KillModeBase"
  ]
}

### fl_kill_cam_mode.LookAtKillerMode._LookAtKillerMode__handleCameraRotation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fl_kill_cam_mode.LookAtKillerMode", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "enemySpottedInsideAOI", 
      "killerIsSpotted"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 1135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fl_kill_cam_mode.LookAtKillerMode._LookAtKillerMode__handleLookAtKillerFlow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fl_kill_cam_mode.LookAtKillerMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 1090, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fl_kill_cam_mode.LookAtKillerMode._LookAtKillerMode__startCameraRotation

- Kind: method
- Signature: (self, simAvailability)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fl_kill_cam_mode.LookAtKillerMode", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "simAvailability"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fl_kill_cam_mode.LookAtKillerMode._handleModeExecution

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fl_kill_cam_mode.LookAtKillerMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 1073, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fl_kill_cam_mode.LookAtKillerMode._leaveMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fl_kill_cam_mode.LookAtKillerMode", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarInputHandler/kill_cam_modes.py", 
    "first_line": 1080, 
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

- fl_kill_cam_mode.FLLookAtKillerMode — DECLARES_METHOD → fl_kill_cam_mode.FLLookAtKillerMode._canSwitchToAllyVehicle (Runtime class dictionary)
- fl_kill_cam_mode.FLLookAtKillerMode — INHERITS → AvatarInputHandler.kill_cam_modes.LookAtKillerMode (Runtime class __bases__)
- fl_kill_cam_mode.LookAtKillerMode — DECLARES_METHOD → fl_kill_cam_mode.LookAtKillerMode._LookAtKillerMode__handleCameraRotation (Runtime class dictionary)
- fl_kill_cam_mode.LookAtKillerMode — DECLARES_METHOD → fl_kill_cam_mode.LookAtKillerMode._LookAtKillerMode__handleLookAtKillerFlow (Runtime class dictionary)
- fl_kill_cam_mode.LookAtKillerMode — DECLARES_METHOD → fl_kill_cam_mode.LookAtKillerMode._LookAtKillerMode__startCameraRotation (Runtime class dictionary)
- fl_kill_cam_mode.LookAtKillerMode — DECLARES_METHOD → fl_kill_cam_mode.LookAtKillerMode._handleModeExecution (Runtime class dictionary)
- fl_kill_cam_mode.LookAtKillerMode — DECLARES_METHOD → fl_kill_cam_mode.LookAtKillerMode._leaveMode (Runtime class dictionary)
- fl_kill_cam_mode.LookAtKillerMode — INHERITS → AvatarInputHandler.kill_cam_modes.KillModeBase (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:44Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 8 relationships.
