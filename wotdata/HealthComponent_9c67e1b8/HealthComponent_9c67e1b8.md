# HealthComponent runtime API

- Module: HealthComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:50:07Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### HealthComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "attribute_count": 1, 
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
  "owner_class": "HealthComponent.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HealthComponent.HealthComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "HealthComponent.HealthComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "oldHealth"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/HealthComponent.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### HealthComponent.HealthComponentDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "attribute_count": 2, 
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
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 136, 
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

- HealthComponent.Event — DECLARES_METHOD → HealthComponent.Event.clear (Runtime class dictionary)
- HealthComponent.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- HealthComponent.HealthComponentDescriptor — INHERITS → __builtin__.object (Runtime class __bases__)
- HealthComponent.HealthComponent — DECLARES_METHOD → HealthComponent.HealthComponent.set_health (Runtime class dictionary)
- HealthComponent.HealthComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- HealthComponent.HealthComponent — INHERITS → cgf_components_common.state_components.HealthComponentDescriptor (Runtime class __bases__)
- HealthComponent.ReplicableDynamicScriptComponent — INHERITS → __builtin__.PyDynamicComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:50:07Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 7 relationships.
