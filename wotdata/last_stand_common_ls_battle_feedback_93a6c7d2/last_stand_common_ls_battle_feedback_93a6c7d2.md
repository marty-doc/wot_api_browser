# last_stand_common.ls_battle_feedback runtime API

- Module: last_stand_common.ls_battle_feedback
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:03:25Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### last_stand_common.ls_battle_feedback

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "LSGameplayAction", 
    "LSGameplayActionID", 
    "absolute_import", 
    "namedtuple", 
    "packGameplayActionFeedback", 
    "unpackGameplayActionFeedback"
  ]
}

### last_stand_common.ls_battle_feedback.LSGameplayAction

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

LSGameplayAction(value, targetID, id)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "id", 
    "targetID", 
    "value"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### last_stand_common.ls_battle_feedback.LSGameplayAction._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand_common.ls_battle_feedback.LSGameplayAction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand_common.ls_battle_feedback.LSGameplayAction._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new LSGameplayAction object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "last_stand_common.ls_battle_feedback.LSGameplayAction", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand_common.ls_battle_feedback.LSGameplayAction._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new LSGameplayAction object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "last_stand_common.ls_battle_feedback.LSGameplayAction", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### last_stand_common.ls_battle_feedback.LSGameplayAction.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.ls_battle_feedback.LSGameplayAction"
}

### last_stand_common.ls_battle_feedback.LSGameplayAction.targetID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.ls_battle_feedback.LSGameplayAction"
}

### last_stand_common.ls_battle_feedback.LSGameplayAction.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand_common.ls_battle_feedback.LSGameplayAction"
}

### last_stand_common.ls_battle_feedback.LSGameplayActionID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "EQUIPMENT_ACTIVATED", 
    "HEALTH_DRAINED_BY_PASSIVE_VAMPIRE", 
    "HEAL_BY_OBELISK", 
    "HEAL_BY_SELF_SITUATIONAL", 
    "MODULES_DAMAGE_BLOCKED", 
    "UNKNOWN", 
    "VEHICLE_REPAIR_INCOMING", 
    "VEHICLE_REPAIR_OUTCOMING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand_common.ls_battle_feedback.namedtuple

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

### last_stand_common.ls_battle_feedback.packGameplayActionFeedback

- Kind: function
- Signature: (action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "action"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/common/last_stand_common/ls_battle_feedback.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand_common.ls_battle_feedback.unpackGameplayActionFeedback

- Kind: function
- Signature: (packedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "packedData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/common/last_stand_common/ls_battle_feedback.py", 
    "first_line": 23, 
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

- last_stand_common.ls_battle_feedback.LSGameplayActionID — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand_common.ls_battle_feedback.LSGameplayAction — DECLARES_METHOD → last_stand_common.ls_battle_feedback.LSGameplayAction._asdict (Runtime class dictionary)
- last_stand_common.ls_battle_feedback.LSGameplayAction — DECLARES_METHOD → last_stand_common.ls_battle_feedback.LSGameplayAction._make (Runtime class dictionary)
- last_stand_common.ls_battle_feedback.LSGameplayAction — DECLARES_METHOD → last_stand_common.ls_battle_feedback.LSGameplayAction._replace (Runtime class dictionary)
- last_stand_common.ls_battle_feedback.LSGameplayAction — DECLARES_PROPERTY → last_stand_common.ls_battle_feedback.LSGameplayAction.id (Runtime property descriptor)
- last_stand_common.ls_battle_feedback.LSGameplayAction — DECLARES_PROPERTY → last_stand_common.ls_battle_feedback.LSGameplayAction.targetID (Runtime property descriptor)
- last_stand_common.ls_battle_feedback.LSGameplayAction — DECLARES_PROPERTY → last_stand_common.ls_battle_feedback.LSGameplayAction.value (Runtime property descriptor)
- last_stand_common.ls_battle_feedback.LSGameplayAction — INHERITS → __builtin__.tuple (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:03:25Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 8 relationships.
