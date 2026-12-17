# vehicles.mechanics.mechanic_inputs.mechanic_arl_input runtime API

- Module: vehicles.mechanics.mechanic_inputs.mechanic_arl_input
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:49Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### vehicles.mechanics.mechanic_inputs.mechanic_arl_input

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "AuxiliaryRocketLauncherInput", 
    "AuxiliaryRocketLauncherInputPredicate", 
    "BaseMechanicInput", 
    "BigWorld", 
    "CTRL_MODE_NAME", 
    "IMechanicStatesListenerLogic", 
    "MechanicInputProfile", 
    "PlayerVehicleInputPredicate", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "avatar_getter", 
    "eventHandler"
  ]
}

### vehicles.mechanics.mechanic_inputs.mechanic_arl_input.AuxiliaryRocketLauncherInput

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

### vehicles.mechanics.mechanic_inputs.mechanic_arl_input.AuxiliaryRocketLauncherInput.onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_arl_input.AuxiliaryRocketLauncherInput", 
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

### vehicles.mechanics.mechanic_inputs.mechanic_arl_input.AuxiliaryRocketLauncherInput.onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_arl_input.AuxiliaryRocketLauncherInput", 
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

### vehicles.mechanics.mechanic_inputs.mechanic_arl_input.AuxiliaryRocketLauncherInputPredicate

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "vehicles.mechanics.mechanic_inputs.mechanic_input_profile.PlayerVehicleInputPredicate"
  ]
}

### vehicles.mechanics.mechanic_inputs.mechanic_arl_input.BaseMechanicInput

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

### vehicles.mechanics.mechanic_inputs.mechanic_arl_input.BaseMechanicInput._register

- Kind: method
- Signature: (self, profile)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_arl_input.BaseMechanicInput", 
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

### vehicles.mechanics.mechanic_inputs.mechanic_arl_input.BaseMechanicInput.onComponentAvatarReady

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_arl_input.BaseMechanicInput", 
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

### vehicles.mechanics.mechanic_inputs.mechanic_arl_input.BaseMechanicInput.onComponentDestroyed

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_arl_input.BaseMechanicInput", 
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

### vehicles.mechanics.mechanic_inputs.mechanic_arl_input.CTRL_MODE_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.mechanic_inputs.mechanic_arl_input.IMechanicStatesListenerLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onStateObservation", 
    "onStatePrepared", 
    "onStateTick", 
    "onStateTransition"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.mechanic_inputs.mechanic_arl_input.IMechanicStatesListenerLogic.onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_arl_input.IMechanicStatesListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_interfaces.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_inputs.mechanic_arl_input.IMechanicStatesListenerLogic.onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_arl_input.IMechanicStatesListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_interfaces.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_inputs.mechanic_arl_input.IMechanicStatesListenerLogic.onStateTick

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_arl_input.IMechanicStatesListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_interfaces.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_inputs.mechanic_arl_input.IMechanicStatesListenerLogic.onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_arl_input.IMechanicStatesListenerLogic", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevState", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_interfaces.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_inputs.mechanic_arl_input.MechanicInputProfile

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

### vehicles.mechanics.mechanic_inputs.mechanic_arl_input.MechanicInputProfile.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_arl_input.MechanicInputProfile", 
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

### vehicles.mechanics.mechanic_inputs.mechanic_arl_input.MechanicInputProfile.attach

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_arl_input.MechanicInputProfile", 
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

### vehicles.mechanics.mechanic_inputs.mechanic_arl_input.MechanicInputProfile.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_arl_input.MechanicInputProfile", 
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

### vehicles.mechanics.mechanic_inputs.mechanic_arl_input.MechanicInputProfile.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_inputs.mechanic_arl_input.MechanicInputProfile", 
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

### vehicles.mechanics.mechanic_inputs.mechanic_arl_input.PlayerVehicleInputPredicate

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

### vehicles.mechanics.mechanic_inputs.mechanic_arl_input.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### vehicles.mechanics.mechanic_inputs.mechanic_arl_input.eventHandler

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/events_handler.py", 
    "first_line": 12, 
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

- vehicles.mechanics.mechanic_inputs.mechanic_arl_input.AuxiliaryRocketLauncherInputPredicate — INHERITS → vehicles.mechanics.mechanic_inputs.mechanic_input_profile.PlayerVehicleInputPredicate (Runtime class __bases__)
- vehicles.mechanics.mechanic_inputs.mechanic_arl_input.AuxiliaryRocketLauncherInput — DECLARES_METHOD → vehicles.mechanics.mechanic_inputs.mechanic_arl_input.AuxiliaryRocketLauncherInput.onStatePrepared (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_arl_input.AuxiliaryRocketLauncherInput — DECLARES_METHOD → vehicles.mechanics.mechanic_inputs.mechanic_arl_input.AuxiliaryRocketLauncherInput.onStateTransition (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_arl_input.AuxiliaryRocketLauncherInput — INHERITS → vehicles.mechanics.mechanic_inputs.mechanic_base_input.BaseMechanicInput (Runtime class __bases__)
- vehicles.mechanics.mechanic_inputs.mechanic_arl_input.AuxiliaryRocketLauncherInput — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_inputs.mechanic_arl_input.BaseMechanicInput — DECLARES_METHOD → vehicles.mechanics.mechanic_inputs.mechanic_arl_input.BaseMechanicInput._register (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_arl_input.BaseMechanicInput — DECLARES_METHOD → vehicles.mechanics.mechanic_inputs.mechanic_arl_input.BaseMechanicInput.onComponentAvatarReady (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_arl_input.BaseMechanicInput — DECLARES_METHOD → vehicles.mechanics.mechanic_inputs.mechanic_arl_input.BaseMechanicInput.onComponentDestroyed (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_arl_input.BaseMechanicInput — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- vehicles.mechanics.mechanic_inputs.mechanic_arl_input.BaseMechanicInput — INHERITS → events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_inputs.mechanic_arl_input.CTRL_MODE_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_inputs.mechanic_arl_input.IMechanicStatesListenerLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_inputs.mechanic_arl_input.IMechanicStatesListenerLogic.onStateObservation (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_arl_input.IMechanicStatesListenerLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_inputs.mechanic_arl_input.IMechanicStatesListenerLogic.onStatePrepared (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_arl_input.IMechanicStatesListenerLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_inputs.mechanic_arl_input.IMechanicStatesListenerLogic.onStateTick (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_arl_input.IMechanicStatesListenerLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_inputs.mechanic_arl_input.IMechanicStatesListenerLogic.onStateTransition (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_arl_input.IMechanicStatesListenerLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_inputs.mechanic_arl_input.MechanicInputProfile — DECLARES_METHOD → vehicles.mechanics.mechanic_inputs.mechanic_arl_input.MechanicInputProfile.activate (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_arl_input.MechanicInputProfile — DECLARES_METHOD → vehicles.mechanics.mechanic_inputs.mechanic_arl_input.MechanicInputProfile.attach (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_arl_input.MechanicInputProfile — DECLARES_METHOD → vehicles.mechanics.mechanic_inputs.mechanic_arl_input.MechanicInputProfile.deactivate (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_arl_input.MechanicInputProfile — DECLARES_METHOD → vehicles.mechanics.mechanic_inputs.mechanic_arl_input.MechanicInputProfile.destroy (Runtime class dictionary)
- vehicles.mechanics.mechanic_inputs.mechanic_arl_input.MechanicInputProfile — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_inputs.mechanic_arl_input.PlayerVehicleInputPredicate — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_inputs.mechanic_arl_input — IMPORTS → BigWorld (Runtime module namespace reference)
- vehicles.mechanics.mechanic_inputs.mechanic_arl_input — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:49Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 24 relationships.
