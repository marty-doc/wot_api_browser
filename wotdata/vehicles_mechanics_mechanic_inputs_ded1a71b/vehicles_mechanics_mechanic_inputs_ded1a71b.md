# vehicles.mechanics.mechanic_inputs runtime API

- Module: vehicles.mechanics.mechanic_inputs
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:49Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### vehicles.mechanics.mechanic_inputs

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "AuxiliaryRocketLauncherInput", 
    "MechanicSingleInput", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "createAuxiliaryRocketLauncherInput", 
    "createMechanicSingleInput", 
    "mechanic_arl_input", 
    "mechanic_base_input", 
    "mechanic_input_profile", 
    "mechanic_single_input"
  ]
}

### vehicles.mechanics.mechanic_inputs.AuxiliaryRocketLauncherInput

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "onStatePrepared", 
    "onStateTransition"
  ], 
  "bases": [
    "vehicles.mechanics.mechanic_inputs.mechanic_base_input.BaseMechanicInput", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

### vehicles.mechanics.mechanic_inputs.AuxiliaryRocketLauncherInput.onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_inputs.AuxiliaryRocketLauncherInput", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_inputs/mechanic_arl_input.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_inputs.AuxiliaryRocketLauncherInput.onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_inputs.AuxiliaryRocketLauncherInput", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevState", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_inputs/mechanic_arl_input.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_inputs.MechanicSingleInput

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

### vehicles.mechanics.mechanic_inputs.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### vehicles.mechanics.mechanic_inputs.createAuxiliaryRocketLauncherInput

- Kind: function
- Signature: (component, switchModeProfileName, switchModeActionName, activateProfileName, activateActionName, switchModeCallback, activateCallback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "component", 
      "switchModeProfileName", 
      "switchModeActionName", 
      "activateProfileName", 
      "activateActionName", 
      "switchModeCallback", 
      "activateCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_inputs/__init__.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_inputs.createMechanicSingleInput

- Kind: function
- Signature: (component, profileName, actionName, inputCallback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "component", 
      "profileName", 
      "actionName", 
      "inputCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_inputs/__init__.py", 
    "first_line": 18, 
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

- vehicles.mechanics.mechanic_inputs.AuxiliaryRocketLauncherInput — DECLARES_METHOD → vehicles.mechanics.mechanic_inputs.AuxiliaryRocketLauncherInput.onStatePrepared (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.AuxiliaryRocketLauncherInput — DECLARES_METHOD → vehicles.mechanics.mechanic_inputs.AuxiliaryRocketLauncherInput.onStateTransition (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.AuxiliaryRocketLauncherInput — INHERITS → vehicles.mechanics.mechanic_inputs.mechanic_base_input.BaseMechanicInput (Runtime class __bases__)
- vehicles.mechanics.mechanic_inputs.AuxiliaryRocketLauncherInput — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_inputs.MechanicSingleInput — INHERITS → vehicles.mechanics.mechanic_inputs.mechanic_base_input.BaseMechanicInput (Runtime class __bases__)
- vehicles.mechanics.mechanic_inputs — IMPORTS → vehicles.mechanics.mechanic_inputs.mechanic_arl_input (Runtime module namespace reference)
- vehicles.mechanics.mechanic_inputs — IMPORTS → vehicles.mechanics.mechanic_inputs.mechanic_base_input (Runtime module namespace reference)
- vehicles.mechanics.mechanic_inputs — IMPORTS → vehicles.mechanics.mechanic_inputs.mechanic_input_profile (Runtime module namespace reference)
- vehicles.mechanics.mechanic_inputs — IMPORTS → vehicles.mechanics.mechanic_inputs.mechanic_single_input (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:49Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 9 relationships.
