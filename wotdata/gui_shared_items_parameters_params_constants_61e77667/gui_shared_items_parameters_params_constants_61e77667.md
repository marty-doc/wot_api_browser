# gui.shared.items_parameters.params_constants runtime API

- Module: gui.shared.items_parameters.params_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:46:21Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### gui.shared.items_parameters.params_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "AUTOCANNON_SHOT_DISTANCE", 
    "EPSILON", 
    "EXTRAS_CAMOUFLAGE", 
    "HIDDEN_PARAM_DEFAULTS", 
    "ITEM_TYPES", 
    "KPI", 
    "MAX_ART_NOTIFICATION_DELAY_PERK_VAL", 
    "MAX_DAMAGED_MODULES_DETECTION_PERK_VAL", 
    "MAX_VISION_RADIUS", 
    "METERS_PER_SECOND_TO_KILOMETERS_PER_HOUR", 
    "MIN_RELATIVE_VALUE", 
    "MIN_VISION_RADIUS", 
    "MODULES", 
    "ONE_HUNDRED_PERCENTS", 
    "PIERCING_DISTANCES", 
    "absolute_import"
  ]
}

### gui.shared.items_parameters.params_constants.AUTOCANNON_SHOT_DISTANCE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.items_parameters.params_constants.EPSILON

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.shared.items_parameters.params_constants.EXTRAS_CAMOUFLAGE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params_constants.ITEM_TYPES

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "shell", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "pet", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleChassis", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "optionalDevice", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleRadio", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "customizationItem", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleEngine", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "equipment", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleTurret", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleGun", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleFuelTank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewBook", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tankman", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewSkin", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.ITEM_TYPES"
}

### gui.shared.items_parameters.params_constants.KPI

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "Name", 
    "Type", 
    "_KPI__isDebuff", 
    "_KPI__isSituational", 
    "_KPI__name", 
    "_KPI__specValue", 
    "_KPI__type", 
    "_KPI__value", 
    "_KPI__vehicleTypes", 
    "getDescriptionR", 
    "getLongDescriptionR", 
    "isDebuff", 
    "isPositive", 
    "name", 
    "situational", 
    "specValue", 
    "type", 
    "value", 
    "vehicleTypes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.items_parameters.params_constants.KPI.getDescriptionR

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_constants.KPI", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/__init__.py", 
    "first_line": 617, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_constants.KPI.getLongDescriptionR

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_constants.KPI", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/__init__.py", 
    "first_line": 623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_constants.KPI.isDebuff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_constants.KPI"
}

### gui.shared.items_parameters.params_constants.KPI.isPositive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_constants.KPI"
}

### gui.shared.items_parameters.params_constants.KPI.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_constants.KPI"
}

### gui.shared.items_parameters.params_constants.KPI.situational

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_constants.KPI"
}

### gui.shared.items_parameters.params_constants.KPI.specValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_constants.KPI"
}

### gui.shared.items_parameters.params_constants.KPI.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_constants.KPI"
}

### gui.shared.items_parameters.params_constants.KPI.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_constants.KPI"
}

### gui.shared.items_parameters.params_constants.KPI.vehicleTypes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_constants.KPI"
}

### gui.shared.items_parameters.params_constants.MAX_ART_NOTIFICATION_DELAY_PERK_VAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.items_parameters.params_constants.MAX_DAMAGED_MODULES_DETECTION_PERK_VAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.items_parameters.params_constants.MAX_VISION_RADIUS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.items_parameters.params_constants.METERS_PER_SECOND_TO_KILOMETERS_PER_HOUR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.shared.items_parameters.params_constants.MIN_RELATIVE_VALUE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.items_parameters.params_constants.MIN_VISION_RADIUS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.items_parameters.params_constants.ONE_HUNDRED_PERCENTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.items_parameters.params_constants.KPI — DECLARES_METHOD → gui.shared.items_parameters.params_constants.KPI.getDescriptionR (Runtime class dictionary)
- gui.shared.items_parameters.params_constants.KPI — DECLARES_METHOD → gui.shared.items_parameters.params_constants.KPI.getLongDescriptionR (Runtime class dictionary)
- gui.shared.items_parameters.params_constants.KPI — DECLARES_PROPERTY → gui.shared.items_parameters.params_constants.KPI.isDebuff (Runtime property descriptor)
- gui.shared.items_parameters.params_constants.KPI — DECLARES_PROPERTY → gui.shared.items_parameters.params_constants.KPI.isPositive (Runtime property descriptor)
- gui.shared.items_parameters.params_constants.KPI — DECLARES_PROPERTY → gui.shared.items_parameters.params_constants.KPI.name (Runtime property descriptor)
- gui.shared.items_parameters.params_constants.KPI — DECLARES_PROPERTY → gui.shared.items_parameters.params_constants.KPI.situational (Runtime property descriptor)
- gui.shared.items_parameters.params_constants.KPI — DECLARES_PROPERTY → gui.shared.items_parameters.params_constants.KPI.specValue (Runtime property descriptor)
- gui.shared.items_parameters.params_constants.KPI — DECLARES_PROPERTY → gui.shared.items_parameters.params_constants.KPI.type (Runtime property descriptor)
- gui.shared.items_parameters.params_constants.KPI — DECLARES_PROPERTY → gui.shared.items_parameters.params_constants.KPI.value (Runtime property descriptor)
- gui.shared.items_parameters.params_constants.KPI — DECLARES_PROPERTY → gui.shared.items_parameters.params_constants.KPI.vehicleTypes (Runtime property descriptor)
- gui.shared.items_parameters.params_constants.KPI — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.params_constants — EXPOSES_RUNTIME_INSTANCE → items.ITEM_TYPES (Instance found in module global namespace)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:46:21Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 12 relationships.
