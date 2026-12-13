# avatar_components.triggers_controller runtime API

- Module: avatar_components.triggers_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:33Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### avatar_components.triggers_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "attribute_count": 9, 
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
  "owner_class": "avatar_components.triggers_controller.TriggersController"
}

### avatar_components.triggers_controller.TriggersController.handleKey

- Kind: method
- Signature: (self, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.triggers_controller.TriggersController"
}

### avatar_components.triggers_controller.TriggersController.onBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.triggers_controller.TriggersController"
}

### avatar_components.triggers_controller.TriggersController.onBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.triggers_controller.TriggersController"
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

- 2026-12-12T22:37:33Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 6 relationships.
