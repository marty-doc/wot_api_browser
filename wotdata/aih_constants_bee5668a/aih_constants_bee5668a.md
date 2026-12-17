# aih_constants runtime API

- Module: aih_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:18Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### aih_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "CHARGE_MARKER_STATE", 
    "CTRL_MODES", 
    "CTRL_MODE_NAME", 
    "CTRL_TYPE", 
    "DEFAULT_GUN_MARKER_STATE", 
    "GUN_MARKER_FLAG", 
    "GUN_MARKER_MIN_SIZE", 
    "GUN_MARKER_TYPE", 
    "GunMarkerState", 
    "MAP_CASE_MODES", 
    "Math", 
    "SHOT_RESULT", 
    "SPG_GUN_MARKER_ELEMENTS_COUNT", 
    "SPG_GUN_MARKER_ELEMENTS_RATE", 
    "SPG_GUN_MARKER_MAX_SIZE", 
    "SPG_GUN_MARKER_MIN_SIZE", 
    "SPG_GUN_MARKER_SCALE_RATE", 
    "STRATEGIC_CAMERA", 
    "ShakeReason", 
    "absolute_import", 
    "namedtuple", 
    "typing"
  ]
}

### aih_constants.CHARGE_MARKER_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "DEFAULT", 
    "DIMMED", 
    "LEFT_ACTIVE", 
    "RIGHT_ACTIVE", 
    "VISIBLE"
  ], 
  "bases": [
    "__builtin__.int"
  ]
}

### aih_constants.CTRL_MODE_NAME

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

### aih_constants.CTRL_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DEVELOPMENT", 
    "OPTIONAL", 
    "USUAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### aih_constants.DEFAULT_GUN_MARKER_STATE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "aih_constants.GunMarkerState"
}

### aih_constants.GUN_MARKER_FLAG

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

### aih_constants.GUN_MARKER_MIN_SIZE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### aih_constants.GUN_MARKER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "CLIENT", 
    "DUAL_ACC", 
    "SERVER", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.int"
  ]
}

### aih_constants.GunMarkerState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "fromGunMarkerInfo"
  ], 
  "bases": [
    "aih_constants.GunMarkerState"
  ]
}

### aih_constants.GunMarkerState.fromGunMarkerInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "aih_constants.GunMarkerState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "gunMarkerInfo", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/aih_constants.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### aih_constants.SHOT_RESULT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "EMPTY", 
    "GREAT_PIERCED", 
    "LITTLE_PIERCED", 
    "NOT_PIERCED", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.int"
  ]
}

### aih_constants.SPG_GUN_MARKER_ELEMENTS_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### aih_constants.SPG_GUN_MARKER_ELEMENTS_RATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### aih_constants.SPG_GUN_MARKER_MAX_SIZE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### aih_constants.SPG_GUN_MARKER_MIN_SIZE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### aih_constants.SPG_GUN_MARKER_SCALE_RATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### aih_constants.STRATEGIC_CAMERA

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

### aih_constants.ShakeReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "HIT", 
    "HIT_NO_DAMAGE", 
    "OWN_SHOT", 
    "OWN_SHOT_DELAYED", 
    "SPLASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### aih_constants.namedtuple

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- aih_constants.CHARGE_MARKER_STATE — INHERITS → __builtin__.int (Runtime class __bases__)
- aih_constants.CTRL_MODE_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- aih_constants.CTRL_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- aih_constants.GUN_MARKER_FLAG — INHERITS → __builtin__.int (Runtime class __bases__)
- aih_constants.GUN_MARKER_TYPE — INHERITS → __builtin__.int (Runtime class __bases__)
- aih_constants.GunMarkerState — DECLARES_METHOD → aih_constants.GunMarkerState.fromGunMarkerInfo (Runtime class dictionary)
- aih_constants.GunMarkerState — INHERITS → aih_constants.GunMarkerState (Runtime class __bases__)
- aih_constants.SHOT_RESULT — INHERITS → __builtin__.int (Runtime class __bases__)
- aih_constants.STRATEGIC_CAMERA — INHERITS → __builtin__.int (Runtime class __bases__)
- aih_constants.ShakeReason — INHERITS → __builtin__.object (Runtime class __bases__)
- aih_constants — EXPOSES_RUNTIME_INSTANCE → aih_constants.GunMarkerState (Instance found in module global namespace)
- aih_constants — IMPORTS → Math (Runtime module namespace reference)
- aih_constants — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:18Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 13 relationships.
