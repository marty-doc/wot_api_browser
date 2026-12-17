# frameworks_common.state_machine.events runtime API

- Module: frameworks_common.state_machine.events
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:56Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### frameworks_common.state_machine.events

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "StateEvent", 
    "StringEvent", 
    "absolute_import", 
    "typing"
  ]
}

### frameworks_common.state_machine.events.StateEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_StateEvent__arguments", 
    "getArgument"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frameworks_common.state_machine.events.StateEvent.getArgument

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks_common.state_machine.events.StateEvent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/frameworks_common/state_machine/events.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks_common.state_machine.events.StringEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_StringEvent__token", 
    "token"
  ], 
  "bases": [
    "frameworks_common.state_machine.events.StateEvent"
  ]
}

### frameworks_common.state_machine.events.StringEvent.token

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frameworks_common.state_machine.events.StringEvent"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- frameworks_common.state_machine.events.StateEvent — DECLARES_METHOD → frameworks_common.state_machine.events.StateEvent.getArgument (Runtime class dictionary)
- frameworks_common.state_machine.events.StateEvent — INHERITS → __builtin__.object (Runtime class __bases__)
- frameworks_common.state_machine.events.StringEvent — DECLARES_PROPERTY → frameworks_common.state_machine.events.StringEvent.token (Runtime property descriptor)
- frameworks_common.state_machine.events.StringEvent — INHERITS → frameworks_common.state_machine.events.StateEvent (Runtime class __bases__)
- frameworks_common.state_machine.events — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:56Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 5 relationships.
