# vehicles.mechanics.mechanic_inputs.mechanic_input_profile runtime API

- Module: vehicles.mechanics.mechanic_inputs.mechanic_input_profile
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:50Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### vehicles.mechanics.mechanic_inputs.mechanic_input_profile

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "Input", 
    "MechanicInputProfile", 
    "PlayerVehicleInputPredicate", 
    "TriggerEvent", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "makeCallbackWeak", 
    "weakref"
  ]
}

### vehicles.mechanics.mechanic_inputs.mechanic_input_profile.MechanicInputProfile

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "activate", 
    "attach", 
    "deactivate", 
    "destroy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.mechanic_inputs.mechanic_input_profile.MechanicInputProfile.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_input_profile.MechanicInputProfile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_inputs/mechanic_input_profile.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_inputs.mechanic_input_profile.MechanicInputProfile.attach

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_input_profile.MechanicInputProfile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_inputs/mechanic_input_profile.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_inputs.mechanic_input_profile.MechanicInputProfile.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_input_profile.MechanicInputProfile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_inputs/mechanic_input_profile.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_inputs.mechanic_input_profile.MechanicInputProfile.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_input_profile.MechanicInputProfile", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_inputs/mechanic_input_profile.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_inputs.mechanic_input_profile.PlayerVehicleInputPredicate

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.mechanic_inputs.mechanic_input_profile.TriggerEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Members:

  Started

  Canceled

  Completed

  OnProcess

  Triggered

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "Canceled", 
    "Completed", 
    "OnProcess", 
    "Started", 
    "Triggered", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### vehicles.mechanics.mechanic_inputs.mechanic_input_profile.TriggerEvent.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_input_profile.TriggerEvent"
}

### vehicles.mechanics.mechanic_inputs.mechanic_input_profile._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### vehicles.mechanics.mechanic_inputs.mechanic_input_profile.makeCallbackWeak

- Kind: function
- Signature: (callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "callback"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/stricted_loading.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicles.mechanics.mechanic_inputs.mechanic_input_profile.MechanicInputProfile — DECLARES_METHOD → vehicles.mechanics.mechanic_inputs.mechanic_input_profile.MechanicInputProfile.activate (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_input_profile.MechanicInputProfile — DECLARES_METHOD → vehicles.mechanics.mechanic_inputs.mechanic_input_profile.MechanicInputProfile.attach (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_input_profile.MechanicInputProfile — DECLARES_METHOD → vehicles.mechanics.mechanic_inputs.mechanic_input_profile.MechanicInputProfile.deactivate (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_input_profile.MechanicInputProfile — DECLARES_METHOD → vehicles.mechanics.mechanic_inputs.mechanic_input_profile.MechanicInputProfile.destroy (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_input_profile.MechanicInputProfile — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_inputs.mechanic_input_profile.PlayerVehicleInputPredicate — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_inputs.mechanic_input_profile.TriggerEvent — DECLARES_PROPERTY → vehicles.mechanics.mechanic_inputs.mechanic_input_profile.TriggerEvent.name (Runtime property descriptor)
- vehicles.mechanics.mechanic_inputs.mechanic_input_profile.TriggerEvent — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- vehicles.mechanics.mechanic_inputs.mechanic_input_profile — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- vehicles.mechanics.mechanic_inputs.mechanic_input_profile — IMPORTS → Input (Runtime module namespace reference)
- vehicles.mechanics.mechanic_inputs.mechanic_input_profile — IMPORTS → logging (Runtime module namespace reference)
- vehicles.mechanics.mechanic_inputs.mechanic_input_profile — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:50Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 12 relationships.
