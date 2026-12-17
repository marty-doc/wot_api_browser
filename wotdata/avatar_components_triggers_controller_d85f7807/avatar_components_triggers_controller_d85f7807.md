# avatar_components.triggers_controller runtime API

- Module: avatar_components.triggers_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:46Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### avatar_components.triggers_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "Event", 
    "TriggersController", 
    "absolute_import"
  ]
}

### avatar_components.triggers_controller.TriggersController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "externalTrigger", 
    "handleKey", 
    "onBecomeNonPlayer", 
    "onBecomePlayer"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### avatar_components.triggers_controller.TriggersController.externalTrigger

- Kind: method
- Signature: (self, eventId, extra)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.triggers_controller.TriggersController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventId", 
      "extra"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/triggers_controller.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.triggers_controller.TriggersController.handleKey

- Kind: method
- Signature: (self, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.triggers_controller.TriggersController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/triggers_controller.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.triggers_controller.TriggersController.onBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.triggers_controller.TriggersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/triggers_controller.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.triggers_controller.TriggersController.onBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.triggers_controller.TriggersController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/triggers_controller.py", 
    "first_line": 15, 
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

- avatar_components.triggers_controller.TriggersController — DECLARES_METHOD → avatar_components.triggers_controller.TriggersController.externalTrigger (Runtime class dictionary)
- avatar_components.triggers_controller.TriggersController — DECLARES_METHOD → avatar_components.triggers_controller.TriggersController.handleKey (Runtime class dictionary)
- avatar_components.triggers_controller.TriggersController — DECLARES_METHOD → avatar_components.triggers_controller.TriggersController.onBecomeNonPlayer (Runtime class dictionary)
- avatar_components.triggers_controller.TriggersController — DECLARES_METHOD → avatar_components.triggers_controller.TriggersController.onBecomePlayer (Runtime class dictionary)
- avatar_components.triggers_controller.TriggersController — INHERITS → __builtin__.object (Runtime class __bases__)
- avatar_components.triggers_controller — IMPORTS → Event (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:46Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 6 relationships.
