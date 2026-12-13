# last_stand_common.ls_battle_feedback runtime API

- Module: last_stand_common.ls_battle_feedback
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:47Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### last_stand_common.ls_battle_feedback

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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
  "attribute_count": 15, 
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
  "owner_class": "last_stand_common.ls_battle_feedback.LSGameplayAction"
}

### last_stand_common.ls_battle_feedback.LSGameplayAction._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new LSGameplayAction object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "last_stand_common.ls_battle_feedback.LSGameplayAction"
}

### last_stand_common.ls_battle_feedback.LSGameplayAction._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new LSGameplayAction object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "last_stand_common.ls_battle_feedback.LSGameplayAction"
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
  "attribute_count": 12, 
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
  "callable": true
}

### last_stand_common.ls_battle_feedback.packGameplayActionFeedback

- Kind: function
- Signature: (action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### last_stand_common.ls_battle_feedback.unpackGameplayActionFeedback

- Kind: function
- Signature: (packedData)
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

- 2026-12-13T12:33:47Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 8 relationships.
