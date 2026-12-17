# notification.BaseMessagesController runtime API

- Module: notification.BaseMessagesController
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:08:32Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### notification.BaseMessagesController

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "BaseMessagesController"
  ]
}

### notification.BaseMessagesController.BaseMessagesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "cleanUp"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### notification.BaseMessagesController.BaseMessagesController.cleanUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "notification.BaseMessagesController.BaseMessagesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/notification/BaseMessagesController.py", 
    "first_line": 6, 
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

- notification.BaseMessagesController.BaseMessagesController — DECLARES_METHOD → notification.BaseMessagesController.BaseMessagesController.cleanUp (Runtime class dictionary)
- notification.BaseMessagesController.BaseMessagesController — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:08:32Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 2 relationships.
