# pet_system_common.EventConfig runtime API

- Module: pet_system_common.EventConfig
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:16Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### pet_system_common.EventConfig

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "EventConfig", 
    "absolute_import", 
    "eventTypes", 
    "pc", 
    "typing"
  ]
}

### pet_system_common.EventConfig.EventConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getEventById", 
    "getEventRewardID", 
    "getEventType", 
    "getEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### pet_system_common.EventConfig.EventConfig.getEventById

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pet_system_common.EventConfig.EventConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/pet_system_common/EventConfig.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pet_system_common.EventConfig.EventConfig.getEventRewardID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pet_system_common.EventConfig.EventConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/pet_system_common/EventConfig.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pet_system_common.EventConfig.EventConfig.getEventType

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pet_system_common.EventConfig.EventConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/pet_system_common/EventConfig.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pet_system_common.EventConfig.EventConfig.getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "pet_system_common.EventConfig.EventConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/pet_system_common/EventConfig.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### pet_system_common.EventConfig.eventTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BASIC", 
    "UNIQUE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### pet_system_common.EventConfig.pc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CONFIG_NAME", 
    "EVENT", 
    "EVENTS", 
    "EVENT_ID", 
    "EVENT_REWARD", 
    "EVENT_TYPE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- pet_system_common.EventConfig.EventConfig — DECLARES_METHOD → pet_system_common.EventConfig.EventConfig.getEventById (Runtime class dictionary)
- pet_system_common.EventConfig.EventConfig — DECLARES_METHOD → pet_system_common.EventConfig.EventConfig.getEventRewardID (Runtime class dictionary)
- pet_system_common.EventConfig.EventConfig — DECLARES_METHOD → pet_system_common.EventConfig.EventConfig.getEventType (Runtime class dictionary)
- pet_system_common.EventConfig.EventConfig — DECLARES_METHOD → pet_system_common.EventConfig.EventConfig.getEvents (Runtime class dictionary)
- pet_system_common.EventConfig.EventConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- pet_system_common.EventConfig.eventTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- pet_system_common.EventConfig.pc — INHERITS → __builtin__.object (Runtime class __bases__)
- pet_system_common.EventConfig — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:16Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 8 relationships.
