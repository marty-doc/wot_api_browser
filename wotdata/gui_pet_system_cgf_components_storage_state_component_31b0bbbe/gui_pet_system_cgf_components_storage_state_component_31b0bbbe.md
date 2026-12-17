# gui.pet_system.cgf_components.storage_state_component runtime API

- Module: gui.pet_system.cgf_components.storage_state_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:10Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### gui.pet_system.cgf_components.storage_state_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "StorageStateComponent", 
    "StorageStateKey", 
    "registerComponent"
  ]
}

### gui.pet_system.cgf_components.storage_state_component.ComponentProperty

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

### gui.pet_system.cgf_components.storage_state_component.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.pet_system.cgf_components.storage_state_component.ComponentProperty", 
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

### gui.pet_system.cgf_components.storage_state_component.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.cgf_components.storage_state_component.ComponentProperty"
}

### gui.pet_system.cgf_components.storage_state_component.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.pet_system.cgf_components.storage_state_component.ComponentProperty"
}

### gui.pet_system.cgf_components.storage_state_component.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.pet_system.cgf_components.storage_state_component.ComponentProperty"
}

### gui.pet_system.cgf_components.storage_state_component.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.pet_system.cgf_components.storage_state_component.ComponentProperty"
}

### gui.pet_system.cgf_components.storage_state_component.StorageStateComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "domain", 
    "editorTitle", 
    "group", 
    "names", 
    "storageObjectKey"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.pet_system.cgf_components.storage_state_component.StorageStateKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ACTIVE", 
    "ALL", 
    "LOCKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.pet_system.cgf_components.storage_state_component.registerComponent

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

- gui.pet_system.cgf_components.storage_state_component.ComponentProperty — DECLARES_METHOD → gui.pet_system.cgf_components.storage_state_component.ComponentProperty.applyIndex (Runtime class dictionary)
- gui.pet_system.cgf_components.storage_state_component.ComponentProperty — DECLARES_PROPERTY → gui.pet_system.cgf_components.storage_state_component.ComponentProperty.index (Runtime property descriptor)
- gui.pet_system.cgf_components.storage_state_component.ComponentProperty — DECLARES_PROPERTY → gui.pet_system.cgf_components.storage_state_component.ComponentProperty.metadata (Runtime property descriptor)
- gui.pet_system.cgf_components.storage_state_component.ComponentProperty — DECLARES_PROPERTY → gui.pet_system.cgf_components.storage_state_component.ComponentProperty.name (Runtime property descriptor)
- gui.pet_system.cgf_components.storage_state_component.ComponentProperty — DECLARES_PROPERTY → gui.pet_system.cgf_components.storage_state_component.ComponentProperty.ownerName (Runtime property descriptor)
- gui.pet_system.cgf_components.storage_state_component.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.pet_system.cgf_components.storage_state_component.StorageStateComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.pet_system.cgf_components.storage_state_component.StorageStateKey — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.pet_system.cgf_components.storage_state_component — IMPORTS → CGF (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:10Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 9 relationships.
