# vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces runtime API

- Module: vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:47Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ITemperatureComponentParams", 
    "ITemperatureGunComponentParams", 
    "ITemperatureGunComponentParamsLogic", 
    "ITemperatureGunMechanicState", 
    "ITemperatureGunMechanicStateLogic", 
    "ITemperatureMechanicState", 
    "absolute_import", 
    "typing"
  ]
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureComponentParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "coolingPerSec", 
    "maxTemperature"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureComponentParams.coolingPerSec

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureComponentParams"
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureComponentParams.maxTemperature

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureComponentParams"
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunComponentParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.temperature.common.mechanic_interfaces.ITemperatureComponentParams", 
    "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunComponentParamsLogic"
  ]
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunComponentParamsLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "coolingDelay", 
    "fromMechanicParams"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunComponentParamsLogic.coolingDelay

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunComponentParamsLogic"
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunComponentParamsLogic.fromMechanicParams

- Kind: method
- Signature: (cls, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunComponentParamsLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/temperature/temperature_gun/mechanic_interfaces.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunMechanicState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.temperature.common.mechanic_interfaces.ITemperatureMechanicState", 
    "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunMechanicStateLogic"
  ]
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunMechanicStateLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "fromComponentStatus", 
    "getCoolingTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunMechanicStateLogic.fromComponentStatus

- Kind: method
- Signature: (cls, status, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunMechanicStateLogic", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "status", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/temperature/temperature_gun/mechanic_interfaces.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunMechanicStateLogic.getCoolingTime

- Kind: method
- Signature: (self, targetTemperature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunMechanicStateLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetTemperature"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/temperature/temperature_gun/mechanic_interfaces.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureMechanicState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "currentTemperature", 
    "maxTemperature", 
    "state", 
    "temperatureProgress"
  ], 
  "bases": [
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureMechanicState.currentTemperature

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureMechanicState"
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureMechanicState.maxTemperature

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureMechanicState"
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureMechanicState.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureMechanicState"
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureMechanicState.temperatureProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureMechanicState"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureComponentParams.coolingPerSec (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureComponentParams.maxTemperature (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureComponentParams — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunComponentParamsLogic — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunComponentParamsLogic.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunComponentParamsLogic — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunComponentParamsLogic.coolingDelay (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunComponentParamsLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunComponentParams — INHERITS → vehicles.mechanics.gun_mechanics.temperature.common.mechanic_interfaces.ITemperatureComponentParams (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunComponentParams — INHERITS → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunComponentParamsLogic (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunMechanicStateLogic — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunMechanicStateLogic.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunMechanicStateLogic — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunMechanicStateLogic.getCoolingTime (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunMechanicStateLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunMechanicState — INHERITS → vehicles.mechanics.gun_mechanics.temperature.common.mechanic_interfaces.ITemperatureMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunMechanicState — INHERITS → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunMechanicStateLogic (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureMechanicState.currentTemperature (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureMechanicState.maxTemperature (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureMechanicState.state (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureMechanicState.temperatureProgress (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureMechanicState — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:47Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 19 relationships.
