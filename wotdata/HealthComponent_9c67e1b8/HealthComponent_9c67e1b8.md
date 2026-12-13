# HealthComponent runtime API

- Module: HealthComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:13Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### HealthComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "Event", 
    "HealthComponent", 
    "HealthComponentDescriptor", 
    "ReplicableDynamicScriptComponent", 
    "absolute_import", 
    "registerReplicableComponent"
  ]
}

### HealthComponent.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### HealthComponent.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HealthComponent.Event"
}

### HealthComponent.HealthComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "health", 
    "maxHealth", 
    "set_health"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent", 
    "cgf_components_common.state_components.HealthComponentDescriptor"
  ]
}

### HealthComponent.HealthComponent.set_health

- Kind: method
- Signature: (self, oldHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "HealthComponent.HealthComponent"
}

### HealthComponent.HealthComponentDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "category", 
    "editorTitle", 
    "health", 
    "maxHealth"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### HealthComponent.ReplicableDynamicScriptComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "cell", 
    "isValid"
  ], 
  "bases": [
    "__builtin__.PyDynamicComponent"
  ]
}

### HealthComponent.registerReplicableComponent

- Kind: function
- Signature: (cls)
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

- HealthComponent.Event — DECLARES_METHOD → HealthComponent.Event.clear (Runtime class dictionary)
- HealthComponent.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- HealthComponent.HealthComponentDescriptor — INHERITS → __builtin__.object (Runtime class __bases__)
- HealthComponent.HealthComponent — DECLARES_METHOD → HealthComponent.HealthComponent.set_health (Runtime class dictionary)
- HealthComponent.HealthComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- HealthComponent.HealthComponent — INHERITS → cgf_components_common.state_components.HealthComponentDescriptor (Runtime class __bases__)
- HealthComponent.ReplicableDynamicScriptComponent — INHERITS → __builtin__.PyDynamicComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:31:13Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 7 relationships.
