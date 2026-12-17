# win_points runtime API

- Module: win_points
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:56Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### win_points

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "DamageSettings", 
    "FLAG_TYPES", 
    "ResMgr", 
    "SoftException", 
    "WinPointsSettings", 
    "WinPointsSoloSettings", 
    "WinPointsTeamOrSoloSettings", 
    "WinPointsTeamSettings", 
    "_CONFIG_FILE", 
    "absolute_import", 
    "g_cache", 
    "init"
  ]
}

### win_points.DamageSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### win_points.FLAG_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BIG", 
    "MEDIUM", 
    "RANGE", 
    "SMALL"
  ], 
  "bases": []
}

### win_points.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### win_points.WinPointsSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "pointsForDamage", 
    "pointsForKill"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### win_points.WinPointsSettings.pointsForDamage

- Kind: method
- Signature: (self, isSolo, forVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "win_points.WinPointsSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isSolo", 
      "forVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/win_points.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### win_points.WinPointsSettings.pointsForKill

- Kind: method
- Signature: (self, isSolo, forVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "win_points.WinPointsSettings", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isSolo", 
      "forVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/win_points.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### win_points.WinPointsSoloSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### win_points.WinPointsTeamOrSoloSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### win_points.WinPointsTeamSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### win_points._CONFIG_FILE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### win_points.init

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
    "filename": "scripts/common/win_points.py", 
    "first_line": 92, 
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

- win_points.DamageSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- win_points.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- win_points.WinPointsSettings — DECLARES_METHOD → win_points.WinPointsSettings.pointsForDamage (Runtime class dictionary)
- win_points.WinPointsSettings — DECLARES_METHOD → win_points.WinPointsSettings.pointsForKill (Runtime class dictionary)
- win_points.WinPointsSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- win_points.WinPointsSoloSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- win_points.WinPointsTeamOrSoloSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- win_points.WinPointsTeamSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- win_points — IMPORTS → ResMgr (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:56Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 9 relationships.
