# vehicles.mechanics.mechanic_inputs.mechanic_single_input runtime API

- Module: vehicles.mechanics.mechanic_inputs.mechanic_single_input
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:50Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### vehicles.mechanics.mechanic_inputs.mechanic_single_input

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BaseMechanicInput", 
    "MechanicInputProfile", 
    "MechanicSingleInput", 
    "absolute_import"
  ]
}

### vehicles.mechanics.mechanic_inputs.mechanic_single_input.BaseMechanicInput

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_register", 
    "onComponentAvatarReady", 
    "onComponentDestroyed"
  ], 
  "bases": [
    "events_containers.common.containers.listener.ContainersListener", 
    "events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic"
  ]
}

### vehicles.mechanics.mechanic_inputs.mechanic_single_input.BaseMechanicInput._register

- Kind: method
- Signature: (self, profile)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_single_input.BaseMechanicInput", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "profile"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_inputs/mechanic_base_input.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_inputs.mechanic_single_input.BaseMechanicInput.onComponentAvatarReady

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_single_input.BaseMechanicInput", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_inputs/mechanic_base_input.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_inputs.mechanic_single_input.BaseMechanicInput.onComponentDestroyed

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_single_input.BaseMechanicInput", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_inputs/mechanic_base_input.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_inputs.mechanic_single_input.MechanicInputProfile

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

### vehicles.mechanics.mechanic_inputs.mechanic_single_input.MechanicInputProfile.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_single_input.MechanicInputProfile", 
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

### vehicles.mechanics.mechanic_inputs.mechanic_single_input.MechanicInputProfile.attach

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_single_input.MechanicInputProfile", 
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

### vehicles.mechanics.mechanic_inputs.mechanic_single_input.MechanicInputProfile.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_single_input.MechanicInputProfile", 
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

### vehicles.mechanics.mechanic_inputs.mechanic_single_input.MechanicInputProfile.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_single_input.MechanicInputProfile", 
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

### vehicles.mechanics.mechanic_inputs.mechanic_single_input.MechanicSingleInput

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "vehicles.mechanics.mechanic_inputs.mechanic_base_input.BaseMechanicInput"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicles.mechanics.mechanic_inputs.mechanic_single_input.BaseMechanicInput — DECLARES_METHOD → vehicles.mechanics.mechanic_inputs.mechanic_single_input.BaseMechanicInput._register (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_single_input.BaseMechanicInput — DECLARES_METHOD → vehicles.mechanics.mechanic_inputs.mechanic_single_input.BaseMechanicInput.onComponentAvatarReady (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_single_input.BaseMechanicInput — DECLARES_METHOD → vehicles.mechanics.mechanic_inputs.mechanic_single_input.BaseMechanicInput.onComponentDestroyed (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_single_input.BaseMechanicInput — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- vehicles.mechanics.mechanic_inputs.mechanic_single_input.BaseMechanicInput — INHERITS → events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_inputs.mechanic_single_input.MechanicInputProfile — DECLARES_METHOD → vehicles.mechanics.mechanic_inputs.mechanic_single_input.MechanicInputProfile.activate (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_single_input.MechanicInputProfile — DECLARES_METHOD → vehicles.mechanics.mechanic_inputs.mechanic_single_input.MechanicInputProfile.attach (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_single_input.MechanicInputProfile — DECLARES_METHOD → vehicles.mechanics.mechanic_inputs.mechanic_single_input.MechanicInputProfile.deactivate (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_single_input.MechanicInputProfile — DECLARES_METHOD → vehicles.mechanics.mechanic_inputs.mechanic_single_input.MechanicInputProfile.destroy (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_single_input.MechanicInputProfile — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_inputs.mechanic_single_input.MechanicSingleInput — INHERITS → vehicles.mechanics.mechanic_inputs.mechanic_base_input.BaseMechanicInput (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:50Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 11 relationships.
