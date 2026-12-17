# cgf_components_common.state_components runtime API

- Module: cgf_components_common.state_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:52:04Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### cgf_components_common.state_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "DEATH_REASON", 
    "DeathComponentDescriptor", 
    "HealthComponentDescriptor", 
    "RemoveOnDeathComponent", 
    "SpawnOnDeathComponent", 
    "StateSwitcherComponent", 
    "VehicleHealthObserverComponent", 
    "_DEFAULT_HEALTH", 
    "absolute_import", 
    "registerComponent"
  ]
}

### cgf_components_common.state_components.ComponentProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components_common.state_components.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components_common.state_components.ComponentProperty", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shift"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components_common.state_components.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components_common.state_components.ComponentProperty"
}

### cgf_components_common.state_components.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components_common.state_components.ComponentProperty"
}

### cgf_components_common.state_components.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components_common.state_components.ComponentProperty"
}

### cgf_components_common.state_components.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components_common.state_components.ComponentProperty"
}

### cgf_components_common.state_components.DEATH_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "DESTROYED", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components_common.state_components.DeathComponentDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "category", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components_common.state_components.HealthComponentDescriptor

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

### cgf_components_common.state_components.RemoveOnDeathComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "category", 
    "delay", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components_common.state_components.SpawnOnDeathComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "attachToGO", 
    "category", 
    "delay", 
    "domain", 
    "editorTitle", 
    "prefabPath"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components_common.state_components.StateSwitcherComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CRITICAL_STATE", 
    "DAMAGED_STATE", 
    "NONE_STATE", 
    "NORMAL_STATE", 
    "getState", 
    "requestState"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### cgf_components_common.state_components.StateSwitcherComponent.getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getState(self: GenericComponents.StateSwitcherComponent) -> int


Attributes JSON:
{
  "owner_class": "cgf_components_common.state_components.StateSwitcherComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getState(self: GenericComponents.StateSwitcherComponent) -> int\n", 
    "kind": "native_callable"
  }
}

### cgf_components_common.state_components.StateSwitcherComponent.requestState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

requestState(self: GenericComponents.StateSwitcherComponent, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "cgf_components_common.state_components.StateSwitcherComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "requestState(self: GenericComponents.StateSwitcherComponent, arg0: int) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components_common.state_components.VehicleHealthObserverComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "state"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components_common.state_components._DEFAULT_HEALTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### cgf_components_common.state_components.registerComponent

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
    "first_line": 127, 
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

- cgf_components_common.state_components.ComponentProperty — DECLARES_METHOD → cgf_components_common.state_components.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components_common.state_components.ComponentProperty — DECLARES_PROPERTY → cgf_components_common.state_components.ComponentProperty.index (Runtime property descriptor)
- cgf_components_common.state_components.ComponentProperty — DECLARES_PROPERTY → cgf_components_common.state_components.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components_common.state_components.ComponentProperty — DECLARES_PROPERTY → cgf_components_common.state_components.ComponentProperty.name (Runtime property descriptor)
- cgf_components_common.state_components.ComponentProperty — DECLARES_PROPERTY → cgf_components_common.state_components.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components_common.state_components.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components_common.state_components.DEATH_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components_common.state_components.DeathComponentDescriptor — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components_common.state_components.HealthComponentDescriptor — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components_common.state_components.RemoveOnDeathComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components_common.state_components.SpawnOnDeathComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components_common.state_components.StateSwitcherComponent — DECLARES_METHOD → cgf_components_common.state_components.StateSwitcherComponent.getState (Runtime class dictionary)
- cgf_components_common.state_components.StateSwitcherComponent — DECLARES_METHOD → cgf_components_common.state_components.StateSwitcherComponent.requestState (Runtime class dictionary)
- cgf_components_common.state_components.StateSwitcherComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- cgf_components_common.state_components.VehicleHealthObserverComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components_common.state_components — IMPORTS → CGF (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:52:04Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 16 relationships.
