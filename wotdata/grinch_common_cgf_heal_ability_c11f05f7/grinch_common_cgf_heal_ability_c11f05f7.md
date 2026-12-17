# grinch_common.cgf.heal_ability runtime API

- Module: grinch_common.cgf.heal_ability
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:55Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### grinch_common.cgf.heal_ability

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "ComponentProperty", 
    "GrinchHealZoneConfigComponent", 
    "GrinchHealZoneTriggerComponent", 
    "Triggers", 
    "absolute_import", 
    "registerComponent", 
    "typing"
  ]
}

### grinch_common.cgf.heal_ability.ComponentProperty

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

### grinch_common.cgf.heal_ability.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.heal_ability.ComponentProperty", 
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

### grinch_common.cgf.heal_ability.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.cgf.heal_ability.ComponentProperty"
}

### grinch_common.cgf.heal_ability.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_common.cgf.heal_ability.ComponentProperty"
}

### grinch_common.cgf.heal_ability.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_common.cgf.heal_ability.ComponentProperty"
}

### grinch_common.cgf.heal_ability.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch_common.cgf.heal_ability.ComponentProperty"
}

### grinch_common.cgf.heal_ability.GrinchHealZoneConfigComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "blockers", 
    "category", 
    "domain", 
    "editorTitle", 
    "factorNames", 
    "factorOperations", 
    "factorValues", 
    "getFactors", 
    "healAmount", 
    "ownerID", 
    "team"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.heal_ability.GrinchHealZoneConfigComponent.getFactors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.heal_ability.GrinchHealZoneConfigComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/cgf/heal_ability.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.cgf.heal_ability.GrinchHealZoneTriggerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "addAffectedVehicle", 
    "affectedVehicles", 
    "category", 
    "domain", 
    "editorTitle", 
    "removeAffectedVehicle", 
    "trigger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch_common.cgf.heal_ability.GrinchHealZoneTriggerComponent.addAffectedVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.heal_ability.GrinchHealZoneTriggerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/cgf/heal_ability.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.cgf.heal_ability.GrinchHealZoneTriggerComponent.affectedVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.heal_ability.GrinchHealZoneTriggerComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/cgf/heal_ability.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.cgf.heal_ability.GrinchHealZoneTriggerComponent.removeAffectedVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch_common.cgf.heal_ability.GrinchHealZoneTriggerComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/cgf/heal_ability.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch_common.cgf.heal_ability.registerComponent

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

- grinch_common.cgf.heal_ability.ComponentProperty — DECLARES_METHOD → grinch_common.cgf.heal_ability.ComponentProperty.applyIndex (Runtime class dictionary)
- grinch_common.cgf.heal_ability.ComponentProperty — DECLARES_PROPERTY → grinch_common.cgf.heal_ability.ComponentProperty.index (Runtime property descriptor)
- grinch_common.cgf.heal_ability.ComponentProperty — DECLARES_PROPERTY → grinch_common.cgf.heal_ability.ComponentProperty.metadata (Runtime property descriptor)
- grinch_common.cgf.heal_ability.ComponentProperty — DECLARES_PROPERTY → grinch_common.cgf.heal_ability.ComponentProperty.name (Runtime property descriptor)
- grinch_common.cgf.heal_ability.ComponentProperty — DECLARES_PROPERTY → grinch_common.cgf.heal_ability.ComponentProperty.ownerName (Runtime property descriptor)
- grinch_common.cgf.heal_ability.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.heal_ability.GrinchHealZoneConfigComponent — DECLARES_METHOD → grinch_common.cgf.heal_ability.GrinchHealZoneConfigComponent.getFactors (Runtime class dictionary)
- grinch_common.cgf.heal_ability.GrinchHealZoneConfigComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.heal_ability.GrinchHealZoneTriggerComponent — DECLARES_METHOD → grinch_common.cgf.heal_ability.GrinchHealZoneTriggerComponent.addAffectedVehicle (Runtime class dictionary)
- grinch_common.cgf.heal_ability.GrinchHealZoneTriggerComponent — DECLARES_METHOD → grinch_common.cgf.heal_ability.GrinchHealZoneTriggerComponent.affectedVehicles (Runtime class dictionary)
- grinch_common.cgf.heal_ability.GrinchHealZoneTriggerComponent — DECLARES_METHOD → grinch_common.cgf.heal_ability.GrinchHealZoneTriggerComponent.removeAffectedVehicle (Runtime class dictionary)
- grinch_common.cgf.heal_ability.GrinchHealZoneTriggerComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch_common.cgf.heal_ability — IMPORTS → BigWorld (Runtime module namespace reference)
- grinch_common.cgf.heal_ability — IMPORTS → CGF (Runtime module namespace reference)
- grinch_common.cgf.heal_ability — IMPORTS → Triggers (Runtime module namespace reference)
- grinch_common.cgf.heal_ability — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:55Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 16 relationships.
