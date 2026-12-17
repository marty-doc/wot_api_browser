# vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces runtime API

- Module: vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:47Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "IMechanicState", 
    "IOverheatGunComponentParams", 
    "IOverheatGunMechanicState", 
    "absolute_import", 
    "typing"
  ]
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IMechanicState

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

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IMechanicState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IMechanicState", 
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

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunComponentParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "fromMechanicParams", 
    "overheatOffPercent", 
    "overheatOffThreshold", 
    "overheatWarnPercent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunComponentParams.fromMechanicParams

- Kind: method
- Signature: (cls, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunComponentParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/temperature/overheat_gun/mechanic_interfaces.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunComponentParams.overheatOffPercent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunComponentParams.overheatOffThreshold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunComponentParams.overheatWarnPercent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunMechanicState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "fromComponentStatus", 
    "isOverheated", 
    "overheatState", 
    "overheatTimeLeft"
  ], 
  "bases": [
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunMechanicState.fromComponentStatus

- Kind: method
- Signature: (cls, overheatState, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunMechanicState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "overheatState", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/temperature/overheat_gun/mechanic_interfaces.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunMechanicState.isOverheated

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunMechanicState.overheatState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunMechanicState.overheatTimeLeft

- Kind: method
- Signature: (self, temperatureGunState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunMechanicState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "temperatureGunState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/temperature/overheat_gun/mechanic_interfaces.py", 
    "first_line": 53, 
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

- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IMechanicState.isTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IMechanicState — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunComponentParams — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunComponentParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunComponentParams.overheatOffPercent (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunComponentParams.overheatOffThreshold (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunComponentParams.overheatWarnPercent (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunComponentParams — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunMechanicState.overheatTimeLeft (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunMechanicState.isOverheated (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunMechanicState.overheatState (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunMechanicState — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:47Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 13 relationships.
