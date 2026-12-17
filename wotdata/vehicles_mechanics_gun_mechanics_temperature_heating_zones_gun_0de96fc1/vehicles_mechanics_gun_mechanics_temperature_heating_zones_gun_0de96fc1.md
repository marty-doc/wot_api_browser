# vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun runtime API

- Module: vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:46Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "DEFAULT_HEATING_ZONES_COMPONENT_PARAMS", 
    "DEFAULT_HEATING_ZONES_MECHANIC_STATE", 
    "HEATING_ZONES_GUN_STATE", 
    "HeatingZonesGunComponentParams", 
    "HeatingZonesGunMechanicState", 
    "IHeatingZonesGunComponentParams", 
    "IHeatingZonesGunMechanicState", 
    "absolute_import", 
    "mechanic_interfaces", 
    "mechanic_models"
  ]
}

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.DEFAULT_HEATING_ZONES_COMPONENT_PARAMS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_HeatingZonesGunComponentParams__mediumZonePercent", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_HeatingZonesGunComponentParams__lowZonePercent", 
      "type": "__builtin__.float"
    }
  ], 
  "class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.DEFAULT_HEATING_ZONES_MECHANIC_STATE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_HeatingZonesGunMechanicState__heatingZoneState", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_HeatingZonesGunMechanicState__params", 
      "type": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunComponentParams"
    }
  ], 
  "class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HEATING_ZONES_GUN_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "HIGH", 
    "IDLE", 
    "LOW", 
    "MEDIUM", 
    "toString"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HEATING_ZONES_GUN_STATE.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HEATING_ZONES_GUN_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 5882, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunComponentParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "fromMechanicParams", 
    "lowZonePercent", 
    "mediumZonePercent"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunComponentParams"
  ]
}

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunComponentParams.fromMechanicParams

- Kind: method
- Signature: (cls, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunComponentParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "params"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/temperature/heating_zones_gun/mechanic_models.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunComponentParams.lowZonePercent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunComponentParams.mediumZonePercent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunMechanicState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "fromComponentStatus", 
    "heatingZoneState", 
    "isComfortZone", 
    "isTransition"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunMechanicState"
  ]
}

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunMechanicState.fromComponentStatus

- Kind: method
- Signature: (cls, heatingZoneState, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunMechanicState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "heatingZoneState", 
      "params"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/temperature/heating_zones_gun/mechanic_models.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunMechanicState.heatingZoneState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunMechanicState.isComfortZone

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunMechanicState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunMechanicState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/temperature/heating_zones_gun/mechanic_models.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunComponentParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "fromMechanicParams", 
    "lowZonePercent", 
    "mediumZonePercent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunComponentParams.fromMechanicParams

- Kind: method
- Signature: (cls, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunComponentParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/temperature/heating_zones_gun/mechanic_interfaces.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunComponentParams.lowZonePercent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunComponentParams.mediumZonePercent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunMechanicState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "fromComponentStatus", 
    "heatingZoneState", 
    "isComfortZone"
  ], 
  "bases": [
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunMechanicState.fromComponentStatus

- Kind: method
- Signature: (cls, heatingZoneState, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunMechanicState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "heatingZoneState", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/temperature/heating_zones_gun/mechanic_interfaces.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunMechanicState.heatingZoneState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunMechanicState.isComfortZone

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunMechanicState"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HEATING_ZONES_GUN_STATE — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HEATING_ZONES_GUN_STATE.toString (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HEATING_ZONES_GUN_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunComponentParams — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunComponentParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunComponentParams.lowZonePercent (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunComponentParams.mediumZonePercent (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunComponentParams — INHERITS → vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunComponentParams (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunMechanicState.isTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunMechanicState.heatingZoneState (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunMechanicState.isComfortZone (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.HeatingZonesGunMechanicState — INHERITS → vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunComponentParams — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunComponentParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunComponentParams.lowZonePercent (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunComponentParams.mediumZonePercent (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunComponentParams — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunMechanicState.heatingZoneState (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunMechanicState.isComfortZone (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.IHeatingZonesGunMechanicState — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun — EXPOSES_RUNTIME_INSTANCE → vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunComponentParams (Instance found in module global namespace)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun — EXPOSES_RUNTIME_INSTANCE → vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models.HeatingZonesGunMechanicState (Instance found in module global namespace)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun — IMPORTS → vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun — IMPORTS → vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_models (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:46Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 23 relationships.
