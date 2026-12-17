# vehicle_systems.components.hull_aiming_controller runtime API

- Module: vehicle_systems.components.hull_aiming_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:18Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### vehicle_systems.components.hull_aiming_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CGF", 
    "HullAimingController", 
    "HullAimingSystem", 
    "VEHICLE_SIEGE_STATE", 
    "absolute_import", 
    "registerComponent"
  ]
}

### vehicle_systems.components.hull_aiming_controller.HullAimingController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "deactivate", 
    "destroy", 
    "domain", 
    "onSiegeStateChanged", 
    "setData", 
    "userVisible", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.components.hull_aiming_controller.HullAimingController.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.hull_aiming_controller.HullAimingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/hull_aiming_controller.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.hull_aiming_controller.HullAimingController.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.hull_aiming_controller.HullAimingController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/hull_aiming_controller.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.hull_aiming_controller.HullAimingController.onSiegeStateChanged

- Kind: method
- Signature: (self, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.hull_aiming_controller.HullAimingController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/hull_aiming_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.hull_aiming_controller.HullAimingController.setData

- Kind: method
- Signature: (self, vehicleFilter, vehicleDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.hull_aiming_controller.HullAimingController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleFilter", 
      "vehicleDescriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/hull_aiming_controller.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.hull_aiming_controller.HullAimingSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "AimingDeactivated", 
    "Reactions", 
    "_HullAimingSystem__deactivateAiming", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### vehicle_systems.components.hull_aiming_controller.HullAimingSystem._HullAimingSystem__deactivateAiming

- Kind: method
- Signature: (self, aimingComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.hull_aiming_controller.HullAimingSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "aimingComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/hull_aiming_controller.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.hull_aiming_controller.HullAimingSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.hull_aiming_controller.HullAimingSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/hull_aiming_controller.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_systems.components.hull_aiming_controller.VEHICLE_SIEGE_STATE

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

### vehicle_systems.components.hull_aiming_controller.VEHICLE_SIEGE_STATE.getMode

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.hull_aiming_controller.VEHICLE_SIEGE_STATE", 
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

### vehicle_systems.components.hull_aiming_controller.VEHICLE_SIEGE_STATE.isEnabled

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.hull_aiming_controller.VEHICLE_SIEGE_STATE", 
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

### vehicle_systems.components.hull_aiming_controller.VEHICLE_SIEGE_STATE.toString

- Kind: method
- Signature: (cls, siegeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.hull_aiming_controller.VEHICLE_SIEGE_STATE", 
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

### vehicle_systems.components.hull_aiming_controller.registerComponent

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

- vehicle_systems.components.hull_aiming_controller.HullAimingController — DECLARES_METHOD → vehicle_systems.components.hull_aiming_controller.HullAimingController.deactivate (Runtime class dictionary)
- vehicle_systems.components.hull_aiming_controller.HullAimingController — DECLARES_METHOD → vehicle_systems.components.hull_aiming_controller.HullAimingController.destroy (Runtime class dictionary)
- vehicle_systems.components.hull_aiming_controller.HullAimingController — DECLARES_METHOD → vehicle_systems.components.hull_aiming_controller.HullAimingController.onSiegeStateChanged (Runtime class dictionary)
- vehicle_systems.components.hull_aiming_controller.HullAimingController — DECLARES_METHOD → vehicle_systems.components.hull_aiming_controller.HullAimingController.setData (Runtime class dictionary)
- vehicle_systems.components.hull_aiming_controller.HullAimingController — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.hull_aiming_controller.HullAimingSystem — DECLARES_METHOD → vehicle_systems.components.hull_aiming_controller.HullAimingSystem._HullAimingSystem__deactivateAiming (Runtime class dictionary)
- vehicle_systems.components.hull_aiming_controller.HullAimingSystem — DECLARES_METHOD → vehicle_systems.components.hull_aiming_controller.HullAimingSystem.update (Runtime class dictionary)
- vehicle_systems.components.hull_aiming_controller.HullAimingSystem — INHERITS → CGF.System (Runtime class __bases__)
- vehicle_systems.components.hull_aiming_controller.VEHICLE_SIEGE_STATE — DECLARES_METHOD → vehicle_systems.components.hull_aiming_controller.VEHICLE_SIEGE_STATE.getMode (Runtime class dictionary)
- vehicle_systems.components.hull_aiming_controller.VEHICLE_SIEGE_STATE — DECLARES_METHOD → vehicle_systems.components.hull_aiming_controller.VEHICLE_SIEGE_STATE.isEnabled (Runtime class dictionary)
- vehicle_systems.components.hull_aiming_controller.VEHICLE_SIEGE_STATE — DECLARES_METHOD → vehicle_systems.components.hull_aiming_controller.VEHICLE_SIEGE_STATE.toString (Runtime class dictionary)
- vehicle_systems.components.hull_aiming_controller — IMPORTS → CGF (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:18Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 12 relationships.
