# post_mortem_common runtime API

- Module: post_mortem_common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:26Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### post_mortem_common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_NAMES", 
    "LOG_ERROR", 
    "POSTMORTEM_FEATURES", 
    "POSTMORTEM_MODIFIERS", 
    "absolute_import", 
    "readPostMortemSection"
  ]
}

### post_mortem_common.LOG_ERROR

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

### post_mortem_common.POSTMORTEM_FEATURES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "DEATH_FREE_CAM", 
    "KILL_CAM", 
    "LOOK_AT_KILLER"
  ], 
  "bases": []
}

### post_mortem_common.POSTMORTEM_MODIFIERS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "DEATH_FREE_CAM", 
    "KILL_CAM", 
    "POST_MORTEM"
  ], 
  "bases": []
}

### post_mortem_common.readPostMortemSection

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "dataSection", 
      "supportedFeatures", 
      "supportedModifiers"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:__builtin__.tuple>", 
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/post_mortem_common.py", 
    "first_line": 21, 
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

No relationships recorded yet.

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:26Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 0 relationships.
