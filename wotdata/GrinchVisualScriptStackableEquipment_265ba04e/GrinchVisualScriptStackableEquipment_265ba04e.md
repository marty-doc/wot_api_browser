# GrinchVisualScriptStackableEquipment runtime API

- Module: GrinchVisualScriptStackableEquipment
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:42:32Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### GrinchVisualScriptStackableEquipment

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "ASPECT", 
    "BigWorld", 
    "EVENT_BUS_SCOPE", 
    "GrinchVisualScriptEquipment", 
    "GrinchVisualScriptStackableEquipment", 
    "StackableAbilityContextClient", 
    "StackableEquipmentUpdateEvent", 
    "absolute_import", 
    "g_eventBus", 
    "vehicles"
  ]
}

### GrinchVisualScriptStackableEquipment.ASPECT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CLIENT", 
    "HANGAR", 
    "SERVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### GrinchVisualScriptStackableEquipment.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_onAvatarReady", 
    "canActivate", 
    "initVSE", 
    "onDestroy", 
    "set_locked", 
    "set_state"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment"
}

### GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment.canActivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment"
}

### GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment.initVSE

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment"
}

### GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment"
}

### GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment.set_locked

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment"
}

### GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment.set_state

- Kind: method
- Signature: (self, prevState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment"
}

### GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_GrinchVisualScriptStackableEquipment__calculateStackReloadTimeLeft", 
    "_maxStacksReached", 
    "_onAvatarReady", 
    "_sendStackableEquipmentEvent", 
    "initVSE", 
    "set_stacks"
  ], 
  "bases": [
    "GrinchVisualScriptEquipment.GrinchVisualScriptEquipment"
  ]
}

### GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment._GrinchVisualScriptStackableEquipment__calculateStackReloadTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment"
}

### GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment._maxStacksReached

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment"
}

### GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment"
}

### GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment._sendStackableEquipmentEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment"
}

### GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment.initVSE

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment"
}

### GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment.set_stacks

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment"
}

### GrinchVisualScriptStackableEquipment.StackableAbilityContextClient

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getAbilityStacks", 
    "updateStacks"
  ], 
  "bases": [
    "visual_script_client.contexts.ability_context.AbilityContextClient"
  ]
}

### GrinchVisualScriptStackableEquipment.StackableAbilityContextClient.getAbilityStacks

- Kind: method
- Signature: (self, *args_, **kwargs_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchVisualScriptStackableEquipment.StackableAbilityContextClient"
}

### GrinchVisualScriptStackableEquipment.StackableAbilityContextClient.updateStacks

- Kind: method
- Signature: (self, stacks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchVisualScriptStackableEquipment.StackableAbilityContextClient"
}

### GrinchVisualScriptStackableEquipment.StackableEquipmentUpdateEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "STACKABLE_EQUIPMENT_UPDATED"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- GrinchVisualScriptStackableEquipment.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- GrinchVisualScriptStackableEquipment.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment — DECLARES_METHOD → GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment._onAvatarReady (Runtime class dictionary)
- GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment — DECLARES_METHOD → GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment.canActivate (Runtime class dictionary)
- GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment — DECLARES_METHOD → GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment.initVSE (Runtime class dictionary)
- GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment — DECLARES_METHOD → GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment.onDestroy (Runtime class dictionary)
- GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment — DECLARES_METHOD → GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment.set_locked (Runtime class dictionary)
- GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment — DECLARES_METHOD → GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment.set_state (Runtime class dictionary)
- GrinchVisualScriptStackableEquipment.GrinchVisualScriptEquipment — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment — DECLARES_METHOD → GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment._GrinchVisualScriptStackableEquipment__calculateStackReloadTimeLeft (Runtime class dictionary)
- GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment — DECLARES_METHOD → GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment._onAvatarReady (Runtime class dictionary)
- GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment — DECLARES_METHOD → GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment._sendStackableEquipmentEvent (Runtime class dictionary)
- GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment — DECLARES_METHOD → GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment.initVSE (Runtime class dictionary)
- GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment — DECLARES_METHOD → GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment.set_stacks (Runtime class dictionary)
- GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment — DECLARES_PROPERTY → GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment._maxStacksReached (Runtime property descriptor)
- GrinchVisualScriptStackableEquipment.GrinchVisualScriptStackableEquipment — INHERITS → GrinchVisualScriptEquipment.GrinchVisualScriptEquipment (Runtime class __bases__)
- GrinchVisualScriptStackableEquipment.StackableAbilityContextClient — DECLARES_METHOD → GrinchVisualScriptStackableEquipment.StackableAbilityContextClient.getAbilityStacks (Runtime class dictionary)
- GrinchVisualScriptStackableEquipment.StackableAbilityContextClient — DECLARES_METHOD → GrinchVisualScriptStackableEquipment.StackableAbilityContextClient.updateStacks (Runtime class dictionary)
- GrinchVisualScriptStackableEquipment.StackableAbilityContextClient — INHERITS → visual_script_client.contexts.ability_context.AbilityContextClient (Runtime class __bases__)
- GrinchVisualScriptStackableEquipment.StackableEquipmentUpdateEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- GrinchVisualScriptStackableEquipment — IMPORTS → BigWorld (Runtime module namespace reference)
- GrinchVisualScriptStackableEquipment — IMPORTS → items.vehicles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:32Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 22 relationships.
