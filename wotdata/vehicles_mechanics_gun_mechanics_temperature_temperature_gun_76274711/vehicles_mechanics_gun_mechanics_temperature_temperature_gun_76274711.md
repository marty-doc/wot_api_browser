# vehicles.mechanics.gun_mechanics.temperature.temperature_gun runtime API

- Module: vehicles.mechanics.gun_mechanics.temperature.temperature_gun
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:47Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "DEFAULT_TEMPERATURE_COMPONENT_PARAMS", 
    "DEFAULT_TEMPERATURE_MECHANIC_STATE", 
    "ITemperatureGunComponentParams", 
    "ITemperatureGunMechanicState", 
    "TEMPERATURE_GUN_STATE", 
    "TemperatureGunAmmoState", 
    "TemperatureGunComponentParams", 
    "TemperatureGunMechanicState", 
    "absolute_import", 
    "mechanic_interfaces", 
    "mechanic_models"
  ]
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.DEFAULT_TEMPERATURE_COMPONENT_PARAMS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_TemperatureGunComponentParams__coolingDelay", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_TemperatureComponentParams__maxTemperature", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_TemperatureComponentParams__coolingPerSec", 
      "type": "__builtin__.float"
    }
  ], 
  "class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.DEFAULT_TEMPERATURE_MECHANIC_STATE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "_isStaticTemperature", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_temperature", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_updateTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_directionFactor", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_coolingSpeed", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_thermalStateID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_state", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_params", 
      "type": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunComponentParams"
    }
  ], 
  "class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.ITemperatureGunComponentParams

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

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.ITemperatureGunMechanicState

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

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TEMPERATURE_GUN_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "COOLING_DELAY", 
    "COOLING_STATES", 
    "STATIC_STATES"
  ], 
  "bases": [
    "constants.TEMPERATURE_MECHANIC_STATE"
  ]
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunAmmoState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "mechanicState"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
  ]
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunAmmoState.mechanicState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunAmmoState"
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunComponentParams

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
    "vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureComponentParams", 
    "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunComponentParamsLogic"
  ]
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunComponentParams.coolingDelay

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunComponentParams.fromMechanicParams

- Kind: method
- Signature: (cls, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunComponentParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "params"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/temperature/temperature_gun/mechanic_models.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunMechanicState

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
    "vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureMechanicState", 
    "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunMechanicStateLogic"
  ]
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunMechanicState.fromComponentStatus

- Kind: method
- Signature: (cls, status, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunMechanicState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "status", 
      "params"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/temperature/temperature_gun/mechanic_models.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunMechanicState.getCoolingTime

- Kind: method
- Signature: (self, targetTemperature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunMechanicState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetTemperature"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/temperature/temperature_gun/mechanic_models.py", 
    "first_line": 55, 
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

- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.ITemperatureGunComponentParams — INHERITS → vehicles.mechanics.gun_mechanics.temperature.common.mechanic_interfaces.ITemperatureComponentParams (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.ITemperatureGunComponentParams — INHERITS → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunComponentParamsLogic (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.ITemperatureGunMechanicState — INHERITS → vehicles.mechanics.gun_mechanics.temperature.common.mechanic_interfaces.ITemperatureMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.ITemperatureGunMechanicState — INHERITS → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunMechanicStateLogic (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TEMPERATURE_GUN_STATE — INHERITS → constants.TEMPERATURE_MECHANIC_STATE (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunAmmoState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunAmmoState.mechanicState (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunAmmoState — INHERITS → gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunComponentParams — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunComponentParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunComponentParams.coolingDelay (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunComponentParams — INHERITS → vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureComponentParams (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunComponentParams — INHERITS → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunComponentParamsLogic (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunMechanicState.getCoolingTime (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunMechanicState — INHERITS → vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.TemperatureGunMechanicState — INHERITS → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunMechanicStateLogic (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun — EXPOSES_RUNTIME_INSTANCE → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunComponentParams (Instance found in module global namespace)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun — EXPOSES_RUNTIME_INSTANCE → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunMechanicState (Instance found in module global namespace)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun — IMPORTS → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun — IMPORTS → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:47Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 19 relationships.
