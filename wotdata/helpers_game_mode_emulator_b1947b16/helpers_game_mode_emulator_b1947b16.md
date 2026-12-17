# helpers.game_mode_emulator runtime API

- Module: helpers.game_mode_emulator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:50:30Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### helpers.game_mode_emulator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ARENA_GAMEPLAY_IDS", 
    "BigWorld", 
    "DEFAULT_ENVIRONMENT", 
    "DEFAULT_VISIBILITY_MASK", 
    "ENVIRONMENT_ARG", 
    "GAME_MODE_ARG", 
    "SpaceVisibilityFlagsFactory", 
    "absolute_import", 
    "createFakeAvatar", 
    "environment", 
    "gameModeVisibilityMask", 
    "sys"
  ]
}

### helpers.game_mode_emulator.DEFAULT_ENVIRONMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.game_mode_emulator.DEFAULT_VISIBILITY_MASK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### helpers.game_mode_emulator.ENVIRONMENT_ARG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.game_mode_emulator.GAME_MODE_ARG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.game_mode_emulator.SpaceVisibilityFlagsFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_g_cache", 
    "create"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.game_mode_emulator.SpaceVisibilityFlagsFactory.create

- Kind: method
- Signature: (geometryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.game_mode_emulator.SpaceVisibilityFlagsFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "geometryName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/SpaceVisibilityFlags.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.game_mode_emulator.createFakeAvatar

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/helpers/game_mode_emulator.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.game_mode_emulator.environment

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
    "filename": "scripts/client/helpers/game_mode_emulator.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.game_mode_emulator.gameModeVisibilityMask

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
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/game_mode_emulator.py", 
    "first_line": 17, 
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

- helpers.game_mode_emulator.SpaceVisibilityFlagsFactory — DECLARES_METHOD → helpers.game_mode_emulator.SpaceVisibilityFlagsFactory.create (Runtime class dictionary)
- helpers.game_mode_emulator.SpaceVisibilityFlagsFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.game_mode_emulator — IMPORTS → BigWorld (Runtime module namespace reference)
- helpers.game_mode_emulator — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:50:30Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 4 relationships.
