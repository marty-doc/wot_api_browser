# gui.sounds.sound_utils runtime API

- Module: gui.sounds.sound_utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:48:10Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### gui.sounds.sound_utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "IS_ADVANCED_LOGGING", 
    "LOG_DEBUG", 
    "SOUND_DEBUG"
  ]
}

### gui.sounds.sound_utils.IS_ADVANCED_LOGGING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.sounds.sound_utils.LOG_DEBUG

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

### gui.sounds.sound_utils.SOUND_DEBUG

- Kind: function
- Signature: (msg, *kargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/sounds/sound_utils.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

No relationships recorded yet.

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:48:10Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 0 relationships.
