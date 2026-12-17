# vehicles.mechanics.gun_mechanics.low_charge_shot.public runtime API

- Module: vehicles.mechanics.gun_mechanics.low_charge_shot.public
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:43Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### vehicles.mechanics.gun_mechanics.low_charge_shot.public

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "DEFAULT_MECHANIC_STATE", 
    "LowChargeShotPublicMechanicState", 
    "LowChargeShotPublicStatesEvents", 
    "LowChargeShotReloadingState", 
    "SERVER_TICK_LENGTH", 
    "absolute_import", 
    "activateEventsContainer", 
    "createLowChargeShotPublicStatesEvents", 
    "mechanic_events", 
    "mechanic_models"
  ]
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.DEFAULT_MECHANIC_STATE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models.LowChargeShotPublicMechanicState"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.LowChargeShotPublicMechanicState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "fromComponentStatus", 
    "isTransition"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models.LowChargeShotPublicMechanicState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.LowChargeShotPublicMechanicState.fromComponentStatus

- Kind: method
- Signature: (cls, state, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.public.LowChargeShotPublicMechanicState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "state", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/low_charge_shot/public/mechanic_models.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.LowChargeShotPublicMechanicState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.public.LowChargeShotPublicMechanicState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/low_charge_shot/public/mechanic_models.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.LowChargeShotPublicStatesEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_createCoreIntegration"
  ], 
  "bases": [
    "vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents"
  ]
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.LowChargeShotPublicStatesEvents._createCoreIntegration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.low_charge_shot.public.LowChargeShotPublicStatesEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/low_charge_shot/public/mechanic_events.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.LowChargeShotReloadingState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALMOST_FINISHED", 
    "EMPTY", 
    "FULL_CHARGE", 
    "INITIAL_RELOAD", 
    "LOW_CHARGE", 
    "NONE", 
    "QUICK_RELOAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.SERVER_TICK_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.activateEventsContainer

- Kind: function
- Signature: (withDebug=True, withCGF=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "withDebug", 
      "withCGF"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/events_containers/common/container_wrappers.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.low_charge_shot.public.createLowChargeShotPublicStatesEvents

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/container_wrappers.py", 
    "first_line": 10, 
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

- vehicles.mechanics.gun_mechanics.low_charge_shot.public.LowChargeShotPublicMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.public.LowChargeShotPublicMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.LowChargeShotPublicMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.public.LowChargeShotPublicMechanicState.isTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.LowChargeShotPublicMechanicState — INHERITS → vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models.LowChargeShotPublicMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.LowChargeShotPublicMechanicState — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.LowChargeShotPublicStatesEvents — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.low_charge_shot.public.LowChargeShotPublicStatesEvents._createCoreIntegration (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.LowChargeShotPublicStatesEvents — INHERITS → vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public.LowChargeShotReloadingState — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public — EXPOSES_RUNTIME_INSTANCE → vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models.LowChargeShotPublicMechanicState (Instance found in module global namespace)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public — IMPORTS → vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_events (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.low_charge_shot.public — IMPORTS → vehicles.mechanics.gun_mechanics.low_charge_shot.public.mechanic_models (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:43Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
