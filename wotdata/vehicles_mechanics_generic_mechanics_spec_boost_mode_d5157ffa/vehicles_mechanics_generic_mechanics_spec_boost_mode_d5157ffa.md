# vehicles.mechanics.generic_mechanics.spec_boost_mode runtime API

- Module: vehicles.mechanics.generic_mechanics.spec_boost_mode
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:39Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### vehicles.mechanics.generic_mechanics.spec_boost_mode

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "DEFAULT_SPEC_BOOST_MODE_PARAMS", 
    "DEFAULT_SPEC_BOOST_MODE_STATE", 
    "ISpecBoostModeMechanicParams", 
    "ISpecBoostModeMechanicState", 
    "SpecBoostModeMechanicParams", 
    "SpecBoostModeMechanicState", 
    "absolute_import", 
    "mechanic_interfaces", 
    "mechanic_models"
  ]
}

### vehicles.mechanics.generic_mechanics.spec_boost_mode.DEFAULT_SPEC_BOOST_MODE_PARAMS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_mechanicVariant", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicParams"
}

### vehicles.mechanics.generic_mechanics.spec_boost_mode.DEFAULT_SPEC_BOOST_MODE_STATE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_SpecBoostModeMechanicState__baseTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_SpecBoostModeMechanicState__state", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_SpecBoostModeMechanicState__endTime", 
      "type": "__builtin__.float"
    }
  ], 
  "class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState"
}

### vehicles.mechanics.generic_mechanics.spec_boost_mode.ISpecBoostModeMechanicParams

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

### vehicles.mechanics.generic_mechanics.spec_boost_mode.ISpecBoostModeMechanicParams.fromMechanicParams

- Kind: method
- Signature: (cls, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.ISpecBoostModeMechanicParams", 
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

### vehicles.mechanics.generic_mechanics.spec_boost_mode.ISpecBoostModeMechanicState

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

### vehicles.mechanics.generic_mechanics.spec_boost_mode.ISpecBoostModeMechanicState.fromComponentStatus

- Kind: method
- Signature: (cls, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.ISpecBoostModeMechanicState", 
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

### vehicles.mechanics.generic_mechanics.spec_boost_mode.ISpecBoostModeMechanicState.progress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.ISpecBoostModeMechanicState"
}

### vehicles.mechanics.generic_mechanics.spec_boost_mode.ISpecBoostModeMechanicState.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.ISpecBoostModeMechanicState"
}

### vehicles.mechanics.generic_mechanics.spec_boost_mode.ISpecBoostModeMechanicState.timeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.ISpecBoostModeMechanicState"
}

### vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "fromMechanicParams"
  ], 
  "bases": [
    "vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicParams", 
    "vehicles.mechanics.common.mechanic_models.MechanicParamsWithVariants"
  ]
}

### vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicParams.fromMechanicParams

- Kind: method
- Signature: (cls, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "params"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/spec_boost_mode/mechanic_models.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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

### vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicState.fromComponentStatus

- Kind: method
- Signature: (cls, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "status"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/spec_boost_mode/mechanic_models.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/spec_boost_mode/mechanic_models.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicState.progress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicState"
}

### vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicState.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicState"
}

### vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicState.timeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicState"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicles.mechanics.generic_mechanics.spec_boost_mode.ISpecBoostModeMechanicParams — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.spec_boost_mode.ISpecBoostModeMechanicParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.ISpecBoostModeMechanicParams — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicWithVariants (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.ISpecBoostModeMechanicState — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.spec_boost_mode.ISpecBoostModeMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.ISpecBoostModeMechanicState — DECLARES_PROPERTY → vehicles.mechanics.generic_mechanics.spec_boost_mode.ISpecBoostModeMechanicState.progress (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.ISpecBoostModeMechanicState — DECLARES_PROPERTY → vehicles.mechanics.generic_mechanics.spec_boost_mode.ISpecBoostModeMechanicState.state (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.ISpecBoostModeMechanicState — DECLARES_PROPERTY → vehicles.mechanics.generic_mechanics.spec_boost_mode.ISpecBoostModeMechanicState.timeLeft (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.ISpecBoostModeMechanicState — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicParams — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicParams — INHERITS → vehicles.mechanics.common.mechanic_models.MechanicParamsWithVariants (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicParams — INHERITS → vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicParams (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicState — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicState — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicState.isTransition (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicState — DECLARES_PROPERTY → vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicState.progress (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicState — DECLARES_PROPERTY → vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicState.state (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicState — DECLARES_PROPERTY → vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicState.timeLeft (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.spec_boost_mode.SpecBoostModeMechanicState — INHERITS → vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces.ISpecBoostModeMechanicState (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.spec_boost_mode — EXPOSES_RUNTIME_INSTANCE → vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicParams (Instance found in module global namespace)
- vehicles.mechanics.generic_mechanics.spec_boost_mode — EXPOSES_RUNTIME_INSTANCE → vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models.SpecBoostModeMechanicState (Instance found in module global namespace)
- vehicles.mechanics.generic_mechanics.spec_boost_mode — IMPORTS → vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_interfaces (Runtime module namespace reference)
- vehicles.mechanics.generic_mechanics.spec_boost_mode — IMPORTS → vehicles.mechanics.generic_mechanics.spec_boost_mode.mechanic_models (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:39Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 20 relationships.
