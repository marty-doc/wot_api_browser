# cgf_components_common.vehicle_mechanics.staged_jet_boosters runtime API

- Module: cgf_components_common.vehicle_mechanics.staged_jet_boosters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:52:06Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### cgf_components_common.vehicle_mechanics.staged_jet_boosters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "StagedJetBoostersControllerDescriptor", 
    "absolute_import"
  ]
}

### cgf_components_common.vehicle_mechanics.staged_jet_boosters.ComponentProperty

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

### cgf_components_common.vehicle_mechanics.staged_jet_boosters.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components_common.vehicle_mechanics.staged_jet_boosters.ComponentProperty", 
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

### cgf_components_common.vehicle_mechanics.staged_jet_boosters.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components_common.vehicle_mechanics.staged_jet_boosters.ComponentProperty"
}

### cgf_components_common.vehicle_mechanics.staged_jet_boosters.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components_common.vehicle_mechanics.staged_jet_boosters.ComponentProperty"
}

### cgf_components_common.vehicle_mechanics.staged_jet_boosters.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components_common.vehicle_mechanics.staged_jet_boosters.ComponentProperty"
}

### cgf_components_common.vehicle_mechanics.staged_jet_boosters.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components_common.vehicle_mechanics.staged_jet_boosters.ComponentProperty"
}

### cgf_components_common.vehicle_mechanics.staged_jet_boosters.StagedJetBoostersControllerDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "left", 
    "right", 
    "stateController"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- cgf_components_common.vehicle_mechanics.staged_jet_boosters.ComponentProperty — DECLARES_METHOD → cgf_components_common.vehicle_mechanics.staged_jet_boosters.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components_common.vehicle_mechanics.staged_jet_boosters.ComponentProperty — DECLARES_PROPERTY → cgf_components_common.vehicle_mechanics.staged_jet_boosters.ComponentProperty.index (Runtime property descriptor)
- cgf_components_common.vehicle_mechanics.staged_jet_boosters.ComponentProperty — DECLARES_PROPERTY → cgf_components_common.vehicle_mechanics.staged_jet_boosters.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components_common.vehicle_mechanics.staged_jet_boosters.ComponentProperty — DECLARES_PROPERTY → cgf_components_common.vehicle_mechanics.staged_jet_boosters.ComponentProperty.name (Runtime property descriptor)
- cgf_components_common.vehicle_mechanics.staged_jet_boosters.ComponentProperty — DECLARES_PROPERTY → cgf_components_common.vehicle_mechanics.staged_jet_boosters.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components_common.vehicle_mechanics.staged_jet_boosters.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components_common.vehicle_mechanics.staged_jet_boosters.StagedJetBoostersControllerDescriptor — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components_common.vehicle_mechanics.staged_jet_boosters — IMPORTS → CGF (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:52:06Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 8 relationships.
