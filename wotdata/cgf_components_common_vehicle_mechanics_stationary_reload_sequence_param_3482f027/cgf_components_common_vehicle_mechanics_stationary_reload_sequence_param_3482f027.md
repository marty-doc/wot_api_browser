# cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component runtime API

- Module: cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:52:06Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "StationaryReloadSequenceParamsComponent", 
    "absolute_import", 
    "registerComponent"
  ]
}

### cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.ComponentProperty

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

### cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.ComponentProperty", 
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

### cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.ComponentProperty"
}

### cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.ComponentProperty"
}

### cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.ComponentProperty"
}

### cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.ComponentProperty"
}

### cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.StationaryReloadSequenceParamsComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "sequenceFinishingLayer", 
    "sequencePreparingLayer"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.registerComponent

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

- cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.ComponentProperty — DECLARES_METHOD → cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.ComponentProperty — DECLARES_PROPERTY → cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.ComponentProperty.index (Runtime property descriptor)
- cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.ComponentProperty — DECLARES_PROPERTY → cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.ComponentProperty — DECLARES_PROPERTY → cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.ComponentProperty.name (Runtime property descriptor)
- cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.ComponentProperty — DECLARES_PROPERTY → cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component.StationaryReloadSequenceParamsComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components_common.vehicle_mechanics.stationary_reload_sequence_params_component — IMPORTS → CGF (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:52:06Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 8 relationships.
