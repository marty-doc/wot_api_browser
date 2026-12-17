# vehicle_systems.vehicle_damage_state runtime API

- Module: vehicle_systems.vehicle_damage_state
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:26Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### vehicle_systems.vehicle_damage_state

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "VehicleDamageState", 
    "absolute_import", 
    "constants"
  ]
}

### vehicle_systems.vehicle_damage_state.VehicleDamageState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "MODEL_STATE_NAMES", 
    "_VehicleDamageState__healthToStateMap", 
    "_VehicleDamageState__stateToModelEffectsMap", 
    "effect", 
    "getState", 
    "getStateParams", 
    "isAlive", 
    "isCrewActive", 
    "isCrewDeath", 
    "isCurrentModelDamaged", 
    "isCurrentModelExploded", 
    "isCurrentModelUndamaged", 
    "isDamagedModel", 
    "isExplodedModel", 
    "isSubmersionDeath", 
    "isUndamagedModel", 
    "modelState", 
    "state", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.vehicle_damage_state.VehicleDamageState.effect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.vehicle_damage_state.VehicleDamageState"
}

### vehicle_systems.vehicle_damage_state.VehicleDamageState.getState

- Kind: method
- Signature: (health, isCrewActive, isUnderWater)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.vehicle_damage_state.VehicleDamageState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "health", 
      "isCrewActive", 
      "isUnderWater"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/vehicle_damage_state.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.vehicle_damage_state.VehicleDamageState.getStateParams

- Kind: method
- Signature: (state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.vehicle_damage_state.VehicleDamageState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/vehicle_damage_state.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.vehicle_damage_state.VehicleDamageState.isAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.vehicle_damage_state.VehicleDamageState"
}

### vehicle_systems.vehicle_damage_state.VehicleDamageState.isCrewActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.vehicle_damage_state.VehicleDamageState"
}

### vehicle_systems.vehicle_damage_state.VehicleDamageState.isCrewDeath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.vehicle_damage_state.VehicleDamageState"
}

### vehicle_systems.vehicle_damage_state.VehicleDamageState.isCurrentModelDamaged

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.vehicle_damage_state.VehicleDamageState"
}

### vehicle_systems.vehicle_damage_state.VehicleDamageState.isCurrentModelExploded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.vehicle_damage_state.VehicleDamageState"
}

### vehicle_systems.vehicle_damage_state.VehicleDamageState.isCurrentModelUndamaged

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.vehicle_damage_state.VehicleDamageState"
}

### vehicle_systems.vehicle_damage_state.VehicleDamageState.isDamagedModel

- Kind: method
- Signature: (model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.vehicle_damage_state.VehicleDamageState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/vehicle_damage_state.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.vehicle_damage_state.VehicleDamageState.isExplodedModel

- Kind: method
- Signature: (model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.vehicle_damage_state.VehicleDamageState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/vehicle_damage_state.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.vehicle_damage_state.VehicleDamageState.isSubmersionDeath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.vehicle_damage_state.VehicleDamageState"
}

### vehicle_systems.vehicle_damage_state.VehicleDamageState.isUndamagedModel

- Kind: method
- Signature: (model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.vehicle_damage_state.VehicleDamageState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/vehicle_damage_state.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.vehicle_damage_state.VehicleDamageState.modelState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.vehicle_damage_state.VehicleDamageState"
}

### vehicle_systems.vehicle_damage_state.VehicleDamageState.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.vehicle_damage_state.VehicleDamageState"
}

### vehicle_systems.vehicle_damage_state.VehicleDamageState.update

- Kind: method
- Signature: (self, health, isCrewActive, isUnderWater)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.vehicle_damage_state.VehicleDamageState", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "health", 
      "isCrewActive", 
      "isUnderWater"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/vehicle_damage_state.py", 
    "first_line": 126, 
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

- vehicle_systems.vehicle_damage_state.VehicleDamageState — DECLARES_METHOD → vehicle_systems.vehicle_damage_state.VehicleDamageState.getState (Runtime class dictionary)
- vehicle_systems.vehicle_damage_state.VehicleDamageState — DECLARES_METHOD → vehicle_systems.vehicle_damage_state.VehicleDamageState.getStateParams (Runtime class dictionary)
- vehicle_systems.vehicle_damage_state.VehicleDamageState — DECLARES_METHOD → vehicle_systems.vehicle_damage_state.VehicleDamageState.isDamagedModel (Runtime class dictionary)
- vehicle_systems.vehicle_damage_state.VehicleDamageState — DECLARES_METHOD → vehicle_systems.vehicle_damage_state.VehicleDamageState.isExplodedModel (Runtime class dictionary)
- vehicle_systems.vehicle_damage_state.VehicleDamageState — DECLARES_METHOD → vehicle_systems.vehicle_damage_state.VehicleDamageState.isUndamagedModel (Runtime class dictionary)
- vehicle_systems.vehicle_damage_state.VehicleDamageState — DECLARES_METHOD → vehicle_systems.vehicle_damage_state.VehicleDamageState.update (Runtime class dictionary)
- vehicle_systems.vehicle_damage_state.VehicleDamageState — DECLARES_PROPERTY → vehicle_systems.vehicle_damage_state.VehicleDamageState.effect (Runtime property descriptor)
- vehicle_systems.vehicle_damage_state.VehicleDamageState — DECLARES_PROPERTY → vehicle_systems.vehicle_damage_state.VehicleDamageState.isAlive (Runtime property descriptor)
- vehicle_systems.vehicle_damage_state.VehicleDamageState — DECLARES_PROPERTY → vehicle_systems.vehicle_damage_state.VehicleDamageState.isCrewActive (Runtime property descriptor)
- vehicle_systems.vehicle_damage_state.VehicleDamageState — DECLARES_PROPERTY → vehicle_systems.vehicle_damage_state.VehicleDamageState.isCrewDeath (Runtime property descriptor)
- vehicle_systems.vehicle_damage_state.VehicleDamageState — DECLARES_PROPERTY → vehicle_systems.vehicle_damage_state.VehicleDamageState.isCurrentModelDamaged (Runtime property descriptor)
- vehicle_systems.vehicle_damage_state.VehicleDamageState — DECLARES_PROPERTY → vehicle_systems.vehicle_damage_state.VehicleDamageState.isCurrentModelExploded (Runtime property descriptor)
- vehicle_systems.vehicle_damage_state.VehicleDamageState — DECLARES_PROPERTY → vehicle_systems.vehicle_damage_state.VehicleDamageState.isCurrentModelUndamaged (Runtime property descriptor)
- vehicle_systems.vehicle_damage_state.VehicleDamageState — DECLARES_PROPERTY → vehicle_systems.vehicle_damage_state.VehicleDamageState.isSubmersionDeath (Runtime property descriptor)
- vehicle_systems.vehicle_damage_state.VehicleDamageState — DECLARES_PROPERTY → vehicle_systems.vehicle_damage_state.VehicleDamageState.modelState (Runtime property descriptor)
- vehicle_systems.vehicle_damage_state.VehicleDamageState — DECLARES_PROPERTY → vehicle_systems.vehicle_damage_state.VehicleDamageState.state (Runtime property descriptor)
- vehicle_systems.vehicle_damage_state.VehicleDamageState — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.vehicle_damage_state — IMPORTS → constants (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:26Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 18 relationships.
