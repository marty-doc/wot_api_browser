# vehicles.mechanics.gun_mechanics.temperature.overheat_gun runtime API

- Module: vehicles.mechanics.gun_mechanics.temperature.overheat_gun
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:46Z
- Symbols: 28
- Resources: 0

## Runtime symbols

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "DEFAULT_OVERHEAT_COMPONENT_PARAMS", 
    "DEFAULT_OVERHEAT_MECHANIC_STATE", 
    "IOverheatGunComponentParams", 
    "IOverheatGunMechanicState", 
    "OVERHEAT_GUN_STATE", 
    "OverheatGunAmmoState", 
    "OverheatGunComponentParams", 
    "OverheatGunMechanicState", 
    "absolute_import", 
    "mechanic_interfaces", 
    "mechanic_models"
  ]
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.DEFAULT_OVERHEAT_COMPONENT_PARAMS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_OverheatGunComponentParams__overheatOffPercent", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_OverheatGunComponentParams__overheatOffThreshold", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_OverheatGunComponentParams__overheatWarnPercent", 
      "type": "__builtin__.float"
    }
  ], 
  "class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.DEFAULT_OVERHEAT_MECHANIC_STATE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_OverheatGunMechanicState__params", 
      "type": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunComponentParams"
    }, 
    {
      "name": "_OverheatGunMechanicState__overheatState", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunComponentParams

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

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunComponentParams.fromMechanicParams

- Kind: method
- Signature: (cls, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunComponentParams", 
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

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunComponentParams.overheatOffPercent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunComponentParams.overheatOffThreshold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunComponentParams.overheatWarnPercent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunMechanicState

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

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunMechanicState.fromComponentStatus

- Kind: method
- Signature: (cls, overheatState, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunMechanicState", 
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

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunMechanicState.isOverheated

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunMechanicState.overheatState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunMechanicState.overheatTimeLeft

- Kind: method
- Signature: (self, temperatureGunState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunMechanicState", 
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

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OVERHEAT_GUN_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "IDLE", 
    "OVERHEATING", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunAmmoState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_OverheatGunAmmoState__sessionProvider", 
    "canShootValidation", 
    "getSpecialReloadMessage"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
  ]
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunAmmoState.canShootValidation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunAmmoState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/temperature/overheat_gun/mechanic_models.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunAmmoState.getSpecialReloadMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunAmmoState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/temperature/overheat_gun/mechanic_models.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunComponentParams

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
    "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunComponentParams"
  ]
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunComponentParams.fromMechanicParams

- Kind: method
- Signature: (cls, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunComponentParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "params"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/temperature/overheat_gun/mechanic_models.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunComponentParams.overheatOffPercent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunComponentParams.overheatOffThreshold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunComponentParams.overheatWarnPercent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunMechanicState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "fromComponentStatus", 
    "isOverheated", 
    "isTransition", 
    "overheatState", 
    "overheatTimeLeft"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunMechanicState"
  ]
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunMechanicState.fromComponentStatus

- Kind: method
- Signature: (cls, overheatState, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunMechanicState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "overheatState", 
      "params"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/temperature/overheat_gun/mechanic_models.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunMechanicState.isOverheated

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunMechanicState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunMechanicState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/temperature/overheat_gun/mechanic_models.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunMechanicState.overheatState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunMechanicState.overheatTimeLeft

- Kind: method
- Signature: (self, temperatureGunState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunMechanicState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "temperatureGunState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/temperature/overheat_gun/mechanic_models.py", 
    "first_line": 83, 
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

- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunComponentParams — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunComponentParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunComponentParams.overheatOffPercent (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunComponentParams.overheatOffThreshold (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunComponentParams.overheatWarnPercent (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunComponentParams — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunMechanicState.overheatTimeLeft (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunMechanicState.isOverheated (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunMechanicState.overheatState (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.IOverheatGunMechanicState — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OVERHEAT_GUN_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunAmmoState.canShootValidation (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunAmmoState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunAmmoState.getSpecialReloadMessage (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunAmmoState — INHERITS → gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunComponentParams — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunComponentParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunComponentParams.overheatOffPercent (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunComponentParams.overheatOffThreshold (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunComponentParams.overheatWarnPercent (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunComponentParams — INHERITS → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunComponentParams (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunMechanicState.isTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunMechanicState.overheatTimeLeft (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunMechanicState.isOverheated (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunMechanicState.overheatState (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun.OverheatGunMechanicState — INHERITS → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces.IOverheatGunMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun — EXPOSES_RUNTIME_INSTANCE → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunComponentParams (Instance found in module global namespace)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun — EXPOSES_RUNTIME_INSTANCE → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models.OverheatGunMechanicState (Instance found in module global namespace)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun — IMPORTS → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_interfaces (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.temperature.overheat_gun — IMPORTS → vehicles.mechanics.gun_mechanics.temperature.overheat_gun.mechanic_models (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:46Z | runtime_introspection | Read-only REPL inventory: 28 symbols and 29 relationships.
