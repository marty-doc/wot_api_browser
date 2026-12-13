# vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models runtime API

- Module: vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:42Z
- Symbols: 55
- Resources: 0

## Runtime symbols

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BigWorld", 
    "IPropellantGunComponentParams", 
    "IPropellantGunMechanicState", 
    "PROPELLANT_GUN_STATE", 
    "PropellantGunComponentParams", 
    "PropellantGunMechanicState", 
    "ReprInjector", 
    "absolute_import", 
    "division", 
    "lerp", 
    "typing"
  ]
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "chargePerSec", 
    "dischargePerSec", 
    "forbiddenShells", 
    "fromMechanicParams", 
    "maxCharge", 
    "maxOvercharge", 
    "stages"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams.chargePerSec

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams.dischargePerSec

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams.forbiddenShells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams.fromMechanicParams

- Kind: method
- Signature: (cls, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams.maxCharge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams.maxOvercharge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams.stages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "currentCharge", 
    "currentStage", 
    "currentThreshold", 
    "fromComponentStatus", 
    "getCurrentDamageFactor", 
    "isAvailable", 
    "isLastStage", 
    "isOvercharge", 
    "isUsableShell", 
    "lastShotCharge", 
    "lastShotTimestamp", 
    "state", 
    "timeLeft"
  ], 
  "bases": [
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.currentCharge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.currentStage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.currentThreshold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.fromComponentStatus

- Kind: method
- Signature: (cls, status, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.getCurrentDamageFactor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.isLastStage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.isOvercharge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.isUsableShell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.lastShotCharge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.lastShotTimestamp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.timeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PROPELLANT_GUN_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CHARGING", 
    "DISCHARGING", 
    "IDLE", 
    "PAUSE", 
    "STATIC_STATES", 
    "_STATE_TO_NAME", 
    "toString"
  ], 
  "bases": []
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PROPELLANT_GUN_STATE.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PROPELLANT_GUN_STATE"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "chargePerSec", 
    "dischargePerSec", 
    "forbiddenShells", 
    "fromMechanicParams", 
    "maxCharge", 
    "maxOvercharge", 
    "stages"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunComponentParams"
  ]
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams.chargePerSec

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams.dischargePerSec

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams.forbiddenShells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams.fromMechanicParams

- Kind: method
- Signature: (cls, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams.maxCharge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams.maxOvercharge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams.stages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "currentCharge", 
    "currentStage", 
    "currentThreshold", 
    "fromComponentStatus", 
    "getCurrentDamageFactor", 
    "isAvailable", 
    "isLastChargeStage", 
    "isLastStage", 
    "isMaxCharged", 
    "isMaxOverCharged", 
    "isOvercharge", 
    "isTransition", 
    "isUsableShell", 
    "lastShotCharge", 
    "lastShotTimestamp", 
    "state", 
    "timeLeft"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState"
  ]
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.currentCharge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.currentStage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.currentThreshold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.fromComponentStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.getCurrentDamageFactor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.isLastChargeStage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.isLastStage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.isMaxCharged

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.isMaxOverCharged

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.isOvercharge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.isUsableShell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.lastShotCharge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.lastShotTimestamp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.timeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.ReprInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.ReprInjector"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.ReprInjector"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.lerp

- Kind: function
- Signature: (a, b, t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams.chargePerSec (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams.dischargePerSec (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams.forbiddenShells (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams.maxCharge (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams.maxOvercharge (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams.stages (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunComponentParams — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.getCurrentDamageFactor (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.currentCharge (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.currentStage (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.currentThreshold (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.isAvailable (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.isLastStage (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.isOvercharge (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.isUsableShell (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.lastShotCharge (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.lastShotTimestamp (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.state (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState.timeLeft (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.IPropellantGunMechanicState — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PROPELLANT_GUN_STATE — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PROPELLANT_GUN_STATE.toString (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams.chargePerSec (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams.dischargePerSec (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams.forbiddenShells (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams.maxCharge (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams.maxOvercharge (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams.stages (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams — INHERITS → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunComponentParams (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.getCurrentDamageFactor (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.isTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.currentCharge (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.currentStage (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.currentThreshold (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.isAvailable (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.isLastChargeStage (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.isLastStage (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.isMaxCharged (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.isMaxOverCharged (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.isOvercharge (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.isUsableShell (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.lastShotCharge (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.lastShotTimestamp (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.state (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState.timeLeft (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState — INHERITS → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.ReprInjector — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.ReprInjector.simple (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.ReprInjector — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.ReprInjector.withParent (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models — IMPORTS → BigWorld (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:42Z | runtime_introspection | Read-only REPL inventory: 55 symbols and 54 relationships.
