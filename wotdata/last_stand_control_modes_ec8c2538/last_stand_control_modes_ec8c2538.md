# last_stand.control_modes runtime API

- Module: last_stand.control_modes
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:59:03Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### last_stand.control_modes

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CommandMapping", 
    "LSArcadeControlMode", 
    "LSSniperControlMode", 
    "absolute_import", 
    "control_modes"
  ]
}

### last_stand.control_modes.LSArcadeControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "handleKeyEvent"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes.ArcadeControlMode"
  ]
}

### last_stand.control_modes.LSArcadeControlMode.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.control_modes.LSArcadeControlMode", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/control_modes.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.control_modes.LSSniperControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "handleKeyEvent"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes.SniperControlMode"
  ]
}

### last_stand.control_modes.LSSniperControlMode.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.control_modes.LSSniperControlMode", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/control_modes.py", 
    "first_line": 16, 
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

- last_stand.control_modes.LSArcadeControlMode — DECLARES_METHOD → last_stand.control_modes.LSArcadeControlMode.handleKeyEvent (Runtime class dictionary)
- last_stand.control_modes.LSArcadeControlMode — INHERITS → AvatarInputHandler.control_modes.ArcadeControlMode (Runtime class __bases__)
- last_stand.control_modes.LSSniperControlMode — DECLARES_METHOD → last_stand.control_modes.LSSniperControlMode.handleKeyEvent (Runtime class dictionary)
- last_stand.control_modes.LSSniperControlMode — INHERITS → AvatarInputHandler.control_modes.SniperControlMode (Runtime class __bases__)
- last_stand.control_modes — IMPORTS → AvatarInputHandler.control_modes (Runtime module namespace reference)
- last_stand.control_modes — IMPORTS → CommandMapping (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:59:03Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 6 relationships.
