# vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces runtime API

- Module: vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:39Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "IMechanicState", 
    "IMechanicWithVariants", 
    "ISpecBoostModeMechanicParams", 
    "ISpecBoostModeMechanicState", 
    "absolute_import", 
    "typing"
  ]
}

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.IMechanicState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isTransition"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.IMechanicState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.IMechanicState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_interfaces.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.IMechanicWithVariants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "mechanicVariant"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.IMechanicWithVariants.mechanicVariant

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.IMechanicWithVariants"
}

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "fromMechanicParams"
  ], 
  "bases": [
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicWithVariants"
  ]
}

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicParams.fromMechanicParams

- Kind: method
- Signature: (cls, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/spec_boost_mode/mechanic_interfaces.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicState.fromComponentStatus

- Kind: method
- Signature: (cls, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "status"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/spec_boost_mode/mechanic_interfaces.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicState.progress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicState"
}

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicState.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicState"
}

### vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicState.timeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicState"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.IMechanicState — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.IMechanicState.isTransition (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.IMechanicState — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.IMechanicWithVariants — DECLARES_PROPERTY → vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.IMechanicWithVariants.mechanicVariant (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.IMechanicWithVariants — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicParams — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicParams — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicWithVariants (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicState — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicState — DECLARES_PROPERTY → vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicState.progress (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicState — DECLARES_PROPERTY → vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicState.state (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicState — DECLARES_PROPERTY → vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicState.timeLeft (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicState — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:39Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 12 relationships.
