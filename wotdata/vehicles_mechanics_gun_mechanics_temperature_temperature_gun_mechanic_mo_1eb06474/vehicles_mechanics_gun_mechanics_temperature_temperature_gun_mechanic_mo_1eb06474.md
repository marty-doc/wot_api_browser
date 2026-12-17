# vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models runtime API

- Module: vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:48Z
- Symbols: 39
- Resources: 0

## Runtime symbols

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BigWorld", 
    "DefaultComponentAmmoState", 
    "ITemperatureGunComponentParamsLogic", 
    "ITemperatureGunMechanicStateLogic", 
    "ReprInjector", 
    "TEMPERATURE_GUN_STATE", 
    "TemperatureComponentParams", 
    "TemperatureGunAmmoState", 
    "TemperatureGunComponentParams", 
    "TemperatureGunMechanicState", 
    "TemperatureMechanicState", 
    "absolute_import", 
    "division", 
    "typing"
  ]
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "canChangeVehicleSetting", 
    "canShootValidation", 
    "getAmmoMode", 
    "getShellReloadTimes", 
    "getShootPossibility", 
    "getShotsAmount", 
    "getSpecialReloadMessage", 
    "isReloadingBlocked"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState"
  ]
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState.canChangeVehicleSetting

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "code"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/states.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState.canShootValidation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/states.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState.getAmmoMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/states.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState.getShellReloadTimes

- Kind: method
- Signature: (self, currShell, shellChangeTime, shells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "currShell", 
      "shellChangeTime", 
      "shells"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/states.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState.getShootPossibility

- Kind: method
- Signature: (self, currentShells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "currentShells"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/states.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState.getShotsAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/states.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState.getSpecialReloadMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/states.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState.isReloadingBlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/components_states/ammo/states.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ITemperatureGunComponentParamsLogic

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

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ITemperatureGunComponentParamsLogic.coolingDelay

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ITemperatureGunComponentParamsLogic"
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ITemperatureGunComponentParamsLogic.fromMechanicParams

- Kind: method
- Signature: (cls, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ITemperatureGunComponentParamsLogic", 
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

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ITemperatureGunMechanicStateLogic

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

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ITemperatureGunMechanicStateLogic.fromComponentStatus

- Kind: method
- Signature: (cls, status, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ITemperatureGunMechanicStateLogic", 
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

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ITemperatureGunMechanicStateLogic.getCoolingTime

- Kind: method
- Signature: (self, targetTemperature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ITemperatureGunMechanicStateLogic", 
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

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ReprInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TEMPERATURE_GUN_STATE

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

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureComponentParams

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
    "vehicles.mechanics.gun_mechanics.temperature.common.mechanic_interfaces.ITemperatureComponentParams"
  ]
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureComponentParams.coolingPerSec

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureComponentParams"
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureComponentParams.maxTemperature

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureComponentParams"
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunAmmoState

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

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunAmmoState.mechanicState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunAmmoState"
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunComponentParams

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

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunComponentParams.coolingDelay

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunComponentParams.fromMechanicParams

- Kind: method
- Signature: (cls, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunComponentParams", 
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

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunMechanicState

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

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunMechanicState.fromComponentStatus

- Kind: method
- Signature: (cls, status, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunMechanicState", 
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

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunMechanicState.getCoolingTime

- Kind: method
- Signature: (self, targetTemperature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunMechanicState", 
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

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_TemperatureMechanicState__getCurrentTemperature", 
    "currentTemperature", 
    "getTransitionKey", 
    "isTransition", 
    "maxTemperature", 
    "state", 
    "temperatureProgress"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.temperature.common.mechanic_interfaces.ITemperatureMechanicState"
  ]
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState._TemperatureMechanicState__getCurrentTemperature

- Kind: method
- Signature: (this, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "this"
    ], 
    "code_flags": 16407, 
    "defaults": [], 
    "filename": "scripts/common/cache.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState.currentTemperature

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState"
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState.getTransitionKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/temperature/common/mechanic_models.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/temperature/common/mechanic_models.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState.maxTemperature

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState"
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState"
}

### vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState.temperatureProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState.canChangeVehicleSetting (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState.canShootValidation (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState.getAmmoMode (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState.getShellReloadTimes (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState.getShootPossibility (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState.getShotsAmount (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState.getSpecialReloadMessage (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState.isReloadingBlocked (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.DefaultComponentAmmoState — INHERITS → gui.battle_control.components_states.ammo.interfaces.IComponentAmmoState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ITemperatureGunComponentParamsLogic — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ITemperatureGunComponentParamsLogic.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ITemperatureGunComponentParamsLogic — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ITemperatureGunComponentParamsLogic.coolingDelay (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ITemperatureGunComponentParamsLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ITemperatureGunMechanicStateLogic — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ITemperatureGunMechanicStateLogic.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ITemperatureGunMechanicStateLogic — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ITemperatureGunMechanicStateLogic.getCoolingTime (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ITemperatureGunMechanicStateLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ReprInjector — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ReprInjector.simple (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ReprInjector — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ReprInjector.withParent (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TEMPERATURE_GUN_STATE — INHERITS → constants.TEMPERATURE_MECHANIC_STATE (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureComponentParams.coolingPerSec (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureComponentParams.maxTemperature (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureComponentParams — INHERITS → vehicles.mechanics.gun_mechanics.temperature.common.mechanic_interfaces.ITemperatureComponentParams (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunAmmoState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunAmmoState.mechanicState (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunAmmoState — INHERITS → gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunComponentParams — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunComponentParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunComponentParams.coolingDelay (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunComponentParams — INHERITS → vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureComponentParams (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunComponentParams — INHERITS → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunComponentParamsLogic (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunMechanicState.getCoolingTime (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunMechanicState — INHERITS → vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models.TemperatureMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureGunMechanicState — INHERITS → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_interfaces.ITemperatureGunMechanicStateLogic (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState._TemperatureMechanicState__getCurrentTemperature (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState.getTransitionKey (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState.isTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState.currentTemperature (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState.maxTemperature (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState.state (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState.temperatureProgress (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models.TemperatureMechanicState — INHERITS → vehicles.mechanics.gun_mechanics.temperature.common.mechanic_interfaces.ITemperatureMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models — IMPORTS → BigWorld (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.temperature.temperature_gun.mechanic_models — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:48Z | runtime_introspection | Read-only REPL inventory: 39 symbols and 42 relationships.
