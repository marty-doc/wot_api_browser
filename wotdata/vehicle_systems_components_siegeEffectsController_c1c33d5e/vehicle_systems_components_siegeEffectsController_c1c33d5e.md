# vehicle_systems.components.siegeEffectsController runtime API

- Module: vehicle_systems.components.siegeEffectsController
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:19Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### vehicle_systems.components.siegeEffectsController

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CGF", 
    "Math", 
    "SiegeEffectsController", 
    "VEHICLE_SIEGE_STATE", 
    "absolute_import", 
    "registerComponent"
  ]
}

### vehicle_systems.components.siegeEffectsController.SiegeEffectsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "SIEGE_IMPULSE", 
    "SIEGE_PROGRESS_NAME", 
    "SIEGE_START_NAME", 
    "_SiegeEffectsController__shake", 
    "destroy", 
    "domain", 
    "onSiegeStateChanged", 
    "tick", 
    "userVisible", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.components.siegeEffectsController.SiegeEffectsController._SiegeEffectsController__shake

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.siegeEffectsController.SiegeEffectsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/siegeEffectsController.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.siegeEffectsController.SiegeEffectsController.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.siegeEffectsController.SiegeEffectsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/siegeEffectsController.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.siegeEffectsController.SiegeEffectsController.onSiegeStateChanged

- Kind: method
- Signature: (self, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.siegeEffectsController.SiegeEffectsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/siegeEffectsController.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.siegeEffectsController.SiegeEffectsController.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.siegeEffectsController.SiegeEffectsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/siegeEffectsController.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.siegeEffectsController.VEHICLE_SIEGE_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "DEFAULT_MODE", 
    "DISABLED", 
    "ENABLED", 
    "PERSISTENT", 
    "PILLBOX_ENABLED", 
    "SIEGE_MODE", 
    "SWITCHING", 
    "SWITCHING_OFF", 
    "SWITCHING_ON", 
    "getMode", 
    "isEnabled", 
    "toString"
  ], 
  "bases": []
}

### vehicle_systems.components.siegeEffectsController.VEHICLE_SIEGE_STATE.getMode

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.siegeEffectsController.VEHICLE_SIEGE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "siegeState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.siegeEffectsController.VEHICLE_SIEGE_STATE.isEnabled

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.siegeEffectsController.VEHICLE_SIEGE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "siegeState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.siegeEffectsController.VEHICLE_SIEGE_STATE.toString

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.siegeEffectsController.VEHICLE_SIEGE_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "siegeState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.siegeEffectsController.registerComponent

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 127, 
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

- vehicle_systems.components.siegeEffectsController.SiegeEffectsController — DECLARES_METHOD → vehicle_systems.components.siegeEffectsController.SiegeEffectsController._SiegeEffectsController__shake (Runtime class dictionary)
- vehicle_systems.components.siegeEffectsController.SiegeEffectsController — DECLARES_METHOD → vehicle_systems.components.siegeEffectsController.SiegeEffectsController.destroy (Runtime class dictionary)
- vehicle_systems.components.siegeEffectsController.SiegeEffectsController — DECLARES_METHOD → vehicle_systems.components.siegeEffectsController.SiegeEffectsController.onSiegeStateChanged (Runtime class dictionary)
- vehicle_systems.components.siegeEffectsController.SiegeEffectsController — DECLARES_METHOD → vehicle_systems.components.siegeEffectsController.SiegeEffectsController.tick (Runtime class dictionary)
- vehicle_systems.components.siegeEffectsController.SiegeEffectsController — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.siegeEffectsController.VEHICLE_SIEGE_STATE — DECLARES_METHOD → vehicle_systems.components.siegeEffectsController.VEHICLE_SIEGE_STATE.getMode (Runtime class dictionary)
- vehicle_systems.components.siegeEffectsController.VEHICLE_SIEGE_STATE — DECLARES_METHOD → vehicle_systems.components.siegeEffectsController.VEHICLE_SIEGE_STATE.isEnabled (Runtime class dictionary)
- vehicle_systems.components.siegeEffectsController.VEHICLE_SIEGE_STATE — DECLARES_METHOD → vehicle_systems.components.siegeEffectsController.VEHICLE_SIEGE_STATE.toString (Runtime class dictionary)
- vehicle_systems.components.siegeEffectsController — IMPORTS → CGF (Runtime module namespace reference)
- vehicle_systems.components.siegeEffectsController — IMPORTS → Math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:19Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
