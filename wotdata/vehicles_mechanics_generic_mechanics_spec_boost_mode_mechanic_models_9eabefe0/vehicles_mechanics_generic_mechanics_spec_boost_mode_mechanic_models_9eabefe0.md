# vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models runtime API

- Module: vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:40Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BigWorld", 
    "ISpecBoostModeMechanicParams", 
    "ISpecBoostModeMechanicState", 
    "MechanicParamsWithVariants", 
    "ReprInjector", 
    "SpecBoostModeMechanicParams", 
    "SpecBoostModeMechanicState", 
    "SpecBoostModeMechanicVariant", 
    "absolute_import", 
    "division", 
    "typing"
  ]
}

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ISpecBoostModeMechanicParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "fromMechanicParams"
  ], 
  "bases": [
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicWithVariants"
  ]
}

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ISpecBoostModeMechanicParams.fromMechanicParams

- Kind: method
- Signature: (cls, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ISpecBoostModeMechanicParams"
}

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ISpecBoostModeMechanicState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "fromComponentStatus", 
    "progress", 
    "state", 
    "timeLeft"
  ], 
  "bases": [
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ISpecBoostModeMechanicState.fromComponentStatus

- Kind: method
- Signature: (cls, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ISpecBoostModeMechanicState"
}

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ISpecBoostModeMechanicState.progress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ISpecBoostModeMechanicState"
}

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ISpecBoostModeMechanicState.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ISpecBoostModeMechanicState"
}

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ISpecBoostModeMechanicState.timeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ISpecBoostModeMechanicState"
}

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.MechanicParamsWithVariants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "mechanicVariant"
  ], 
  "bases": [
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicWithVariants"
  ]
}

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.MechanicParamsWithVariants.mechanicVariant

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.MechanicParamsWithVariants"
}

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ReprInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ReprInjector"
}

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ReprInjector"
}

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "fromMechanicParams"
  ], 
  "bases": [
    "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicParams", 
    "vehicles.mechanics.common.mechanic_models.MechanicParamsWithVariants"
  ]
}

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicParams.fromMechanicParams

- Kind: method
- Signature: (cls, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicParams"
}

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "fromComponentStatus", 
    "isTransition", 
    "progress", 
    "state", 
    "timeLeft"
  ], 
  "bases": [
    "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicState"
  ]
}

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState.fromComponentStatus

- Kind: method
- Signature: (cls, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState"
}

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState"
}

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState.progress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState"
}

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState"
}

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState.timeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState"
}

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicVariant

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "COMBAT_THROTTLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "items.vehicle_mechanics_types.VehicleMechanicVariant", 
    "enum.Enum"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ISpecBoostModeMechanicParams — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ISpecBoostModeMechanicParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ISpecBoostModeMechanicParams — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicWithVariants (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ISpecBoostModeMechanicState — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ISpecBoostModeMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ISpecBoostModeMechanicState — DECLARES_PROPERTY → vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ISpecBoostModeMechanicState.progress (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ISpecBoostModeMechanicState — DECLARES_PROPERTY → vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ISpecBoostModeMechanicState.state (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ISpecBoostModeMechanicState — DECLARES_PROPERTY → vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ISpecBoostModeMechanicState.timeLeft (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ISpecBoostModeMechanicState — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.MechanicParamsWithVariants — DECLARES_PROPERTY → vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.MechanicParamsWithVariants.mechanicVariant (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.MechanicParamsWithVariants — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicWithVariants (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ReprInjector — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ReprInjector.simple (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ReprInjector — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ReprInjector.withParent (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicParams — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicParams — INHERITS → vehicles.mechanics.common.mechanic_models.MechanicParamsWithVariants (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicParams — INHERITS → vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicParams (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState.isTransition (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState — DECLARES_PROPERTY → vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState.progress (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState — DECLARES_PROPERTY → vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState.state (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState — DECLARES_PROPERTY → vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState.timeLeft (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState — INHERITS → vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicState (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicVariant — INHERITS → enum.Enum (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicVariant — INHERITS → items.vehicle_mechanics_types.VehicleMechanicVariant (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models — IMPORTS → BigWorld (Runtime module namespace reference)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:40Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 25 relationships.
