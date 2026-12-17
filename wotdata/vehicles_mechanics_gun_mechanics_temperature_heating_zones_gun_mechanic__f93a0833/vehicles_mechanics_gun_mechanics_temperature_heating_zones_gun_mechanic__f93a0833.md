# vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces runtime API

- Module: vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:46Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "IHeatingZonesGunComponentParams", 
    "IHeatingZonesGunMechanicState", 
    "IMechanicState", 
    "absolute_import", 
    "typing"
  ]
}

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunComponentParams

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

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunComponentParams.fromMechanicParams

- Kind: method
- Signature: (cls, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunComponentParams", 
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

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunComponentParams.lowZonePercent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunComponentParams.mediumZonePercent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunMechanicState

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

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunMechanicState.fromComponentStatus

- Kind: method
- Signature: (cls, heatingZoneState, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunMechanicState", 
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

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunMechanicState.heatingZoneState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunMechanicState.isComfortZone

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IMechanicState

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

### vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IMechanicState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IMechanicState", 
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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunComponentParams — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunComponentParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunComponentParams.lowZonePercent (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunComponentParams.mediumZonePercent (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunComponentParams — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunMechanicState.heatingZoneState (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunMechanicState.isComfortZone (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IHeatingZonesGunMechanicState — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IMechanicState.isTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces.IMechanicState — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.heating_zones_gun.mechanic_interfaces — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:46Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 11 relationships.
