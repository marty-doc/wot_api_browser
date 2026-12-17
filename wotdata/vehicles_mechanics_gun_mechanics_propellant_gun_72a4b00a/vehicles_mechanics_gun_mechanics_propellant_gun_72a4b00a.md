# vehicles.mechanics.gun_mechanics.propellant_gun runtime API

- Module: vehicles.mechanics.gun_mechanics.propellant_gun
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:43Z
- Symbols: 58
- Resources: 0

## Runtime symbols

### vehicles.mechanics.gun_mechanics.propellant_gun

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "DEFAULT_PROPELLANT_GUN_MECHANIC_STATE", 
    "DEFAULT_PROPELLANT_GUN_PARAMS", 
    "IPropellantGunComponentParams", 
    "IPropellantGunMechanicState", 
    "PROPELLANT_GUN_STATE", 
    "PropellantGunComponentParams", 
    "PropellantGunMechanicState", 
    "PropellantStatesEvents", 
    "SERVER_TICK_LENGTH", 
    "absolute_import", 
    "activateEventsContainer", 
    "createPropellantStatesEvents", 
    "mechanic_events", 
    "mechanic_interfaces", 
    "mechanic_models", 
    "typing"
  ]
}

### vehicles.mechanics.gun_mechanics.propellant_gun.DEFAULT_PROPELLANT_GUN_MECHANIC_STATE

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    {
      "name": "_PropellantGunMechanicState__isOvercharge", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_PropellantGunMechanicState__overchargeStageCount", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_PropellantGunMechanicState__state", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_PropellantGunMechanicState__isSwitchCooldownActive", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_PropellantGunMechanicState__params", 
      "type": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams"
    }, 
    {
      "name": "_PropellantGunMechanicState__stageID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_PropellantGunMechanicState__chargeProgress", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_PropellantGunMechanicState__lastShotCharge", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_PropellantGunMechanicState__lastShotTimestamp", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_PropellantGunMechanicState__updateTime", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_PropellantGunMechanicState__isForbiddenShell", 
      "type": "__builtin__.bool"
    }
  ], 
  "class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.DEFAULT_PROPELLANT_GUN_PARAMS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_PropellantGunComponentParams__forbiddenShells", 
      "type": "__builtin__.set"
    }, 
    {
      "name": "_PropellantGunComponentParams__stages", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_PropellantGunComponentParams__chargePerSec", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_PropellantGunComponentParams__maxOvercharge", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_PropellantGunComponentParams__dischargePerSec", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_PropellantGunComponentParams__maxCharge", 
      "type": "__builtin__.float"
    }
  ], 
  "class": "vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams.chargePerSec

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams.dischargePerSec

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams.forbiddenShells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams.fromMechanicParams

- Kind: method
- Signature: (cls, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/propellant_gun/mechanic_interfaces.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams.maxCharge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams.maxOvercharge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams.stages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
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

### vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.currentCharge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.currentStage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.currentThreshold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.fromComponentStatus

- Kind: method
- Signature: (cls, status, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "status", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/propellant_gun/mechanic_interfaces.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.getCurrentDamageFactor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progress"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/propellant_gun/mechanic_interfaces.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.isLastStage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.isOvercharge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.isUsableShell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.lastShotCharge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.lastShotTimestamp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.timeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.PROPELLANT_GUN_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### vehicles.mechanics.gun_mechanics.propellant_gun.PROPELLANT_GUN_STATE.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PROPELLANT_GUN_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 6314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams.chargePerSec

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams.dischargePerSec

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams.forbiddenShells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams.fromMechanicParams

- Kind: method
- Signature: (cls, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "params"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/propellant_gun/mechanic_models.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams.maxCharge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams.maxOvercharge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams.stages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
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

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.currentCharge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.currentStage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.currentThreshold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.fromComponentStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "status", 
      "params", 
      "isForbiddenShell"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/propellant_gun/mechanic_models.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.getCurrentDamageFactor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progress"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/propellant_gun/mechanic_models.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.isLastChargeStage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.isLastStage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.isMaxCharged

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.isMaxOverCharged

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.isOvercharge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/propellant_gun/mechanic_models.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.isUsableShell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.lastShotCharge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.lastShotTimestamp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.timeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantStatesEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_createCoreIntegration"
  ], 
  "bases": [
    "vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents"
  ]
}

### vehicles.mechanics.gun_mechanics.propellant_gun.PropellantStatesEvents._createCoreIntegration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.propellant_gun.PropellantStatesEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/gun_mechanics/propellant_gun/mechanic_events.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.propellant_gun.SERVER_TICK_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### vehicles.mechanics.gun_mechanics.propellant_gun.activateEventsContainer

- Kind: function
- Signature: (withDebug=True, withCGF=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "withDebug", 
      "withCGF"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/events_containers/common/container_wrappers.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.propellant_gun.createPropellantStatesEvents

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/container_wrappers.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams.chargePerSec (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams.dischargePerSec (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams.forbiddenShells (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams.maxCharge (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams.maxOvercharge (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams.stages (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunComponentParams — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.getCurrentDamageFactor (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.currentCharge (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.currentStage (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.currentThreshold (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.isAvailable (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.isLastStage (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.isOvercharge (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.isUsableShell (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.lastShotCharge (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.lastShotTimestamp (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.state (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState.timeLeft (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.IPropellantGunMechanicState — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.propellant_gun.PROPELLANT_GUN_STATE — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.propellant_gun.PROPELLANT_GUN_STATE.toString (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams.fromMechanicParams (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams.chargePerSec (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams.dischargePerSec (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams.forbiddenShells (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams.maxCharge (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams.maxOvercharge (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams.stages (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunComponentParams — INHERITS → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunComponentParams (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.fromComponentStatus (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.getCurrentDamageFactor (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.isTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.currentCharge (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.currentStage (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.currentThreshold (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.isAvailable (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.isLastChargeStage (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.isLastStage (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.isMaxCharged (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.isMaxOverCharged (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.isOvercharge (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.isUsableShell (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.lastShotCharge (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.lastShotTimestamp (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.state (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState.timeLeft (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantGunMechanicState — INHERITS → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantStatesEvents — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.propellant_gun.PropellantStatesEvents._createCoreIntegration (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.propellant_gun.PropellantStatesEvents — INHERITS → vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.propellant_gun — EXPOSES_RUNTIME_INSTANCE → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams (Instance found in module global namespace)
- vehicles.mechanics.gun_mechanics.propellant_gun — EXPOSES_RUNTIME_INSTANCE → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState (Instance found in module global namespace)
- vehicles.mechanics.gun_mechanics.propellant_gun — IMPORTS → typing (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.propellant_gun — IMPORTS → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_events (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.propellant_gun — IMPORTS → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.propellant_gun — IMPORTS → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:43Z | runtime_introspection | Read-only REPL inventory: 58 symbols and 57 relationships.
