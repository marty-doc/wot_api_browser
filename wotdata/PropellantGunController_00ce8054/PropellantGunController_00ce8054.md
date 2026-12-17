# PropellantGunController runtime API

- Module: PropellantGunController
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:30Z
- Symbols: 90
- Resources: 0

## Runtime symbols

### PropellantGunController

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "DEFAULT_PROPELLANT_GUN_MECHANIC_STATE", 
    "DEFAULT_PROPELLANT_GUN_PARAMS", 
    "IGunMechanicComponent", 
    "IMechanicCommandsComponent", 
    "IMechanicStatesComponent", 
    "PropellantGunComponentParams", 
    "PropellantGunController", 
    "PropellantGunMechanicState", 
    "ReprInjector", 
    "VehicleDynamicComponent", 
    "VehicleMechanicCommand", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "createMechanicCommandsEvents", 
    "createMechanicPrefabSpawner", 
    "createPropellantStatesEvents", 
    "eventHandler", 
    "getVehicleDescrMechanicParams", 
    "ifPlayerVehicle", 
    "typing"
  ]
}

### PropellantGunController.DEFAULT_PROPELLANT_GUN_MECHANIC_STATE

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

### PropellantGunController.DEFAULT_PROPELLANT_GUN_PARAMS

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

### PropellantGunController.IGunMechanicComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "vehicles.components.component_interfaces.IVehicleGunSlotComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic"
  ]
}

### PropellantGunController.IMechanicCommandsComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "commandsEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### PropellantGunController.IMechanicCommandsComponent.commandsEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PropellantGunController.IMechanicCommandsComponent"
}

### PropellantGunController.IMechanicStatesComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getMechanicState", 
    "statesEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### PropellantGunController.IMechanicStatesComponent.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PropellantGunController.IMechanicStatesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_interfaces.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PropellantGunController.IMechanicStatesComponent.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PropellantGunController.IMechanicStatesComponent"
}

### PropellantGunController.PropellantGunComponentParams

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

### PropellantGunController.PropellantGunComponentParams.chargePerSec

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PropellantGunController.PropellantGunComponentParams"
}

### PropellantGunController.PropellantGunComponentParams.dischargePerSec

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PropellantGunController.PropellantGunComponentParams"
}

### PropellantGunController.PropellantGunComponentParams.forbiddenShells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PropellantGunController.PropellantGunComponentParams"
}

### PropellantGunController.PropellantGunComponentParams.fromMechanicParams

- Kind: method
- Signature: (cls, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PropellantGunController.PropellantGunComponentParams", 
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

### PropellantGunController.PropellantGunComponentParams.maxCharge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PropellantGunController.PropellantGunComponentParams"
}

### PropellantGunController.PropellantGunComponentParams.maxOvercharge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PropellantGunController.PropellantGunComponentParams"
}

### PropellantGunController.PropellantGunComponentParams.stages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PropellantGunController.PropellantGunComponentParams"
}

### PropellantGunController.PropellantGunController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_PropellantGunController__updateMechanicState", 
    "_collectComponentParams", 
    "_onAppearanceReady", 
    "_onComponentAppearanceUpdate", 
    "commandsEvents", 
    "getComponentParams", 
    "getMechanicState", 
    "onCurrentShellChanged", 
    "onDestroy", 
    "set_status", 
    "statesEvents", 
    "tryActivate", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IGunMechanicComponent", 
    "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent"
  ]
}

### PropellantGunController.PropellantGunController._PropellantGunController__updateMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PropellantGunController.PropellantGunController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/PropellantGunController.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PropellantGunController.PropellantGunController._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PropellantGunController.PropellantGunController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeDescriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/PropellantGunController.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PropellantGunController.PropellantGunController._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PropellantGunController.PropellantGunController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/PropellantGunController.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PropellantGunController.PropellantGunController._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PropellantGunController.PropellantGunController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/PropellantGunController.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### PropellantGunController.PropellantGunController.commandsEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PropellantGunController.PropellantGunController"
}

### PropellantGunController.PropellantGunController.getComponentParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PropellantGunController.PropellantGunController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/PropellantGunController.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PropellantGunController.PropellantGunController.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PropellantGunController.PropellantGunController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/PropellantGunController.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PropellantGunController.PropellantGunController.onCurrentShellChanged

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PropellantGunController.PropellantGunController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleComponent"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/component_wrappers.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### PropellantGunController.PropellantGunController.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PropellantGunController.PropellantGunController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/PropellantGunController.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PropellantGunController.PropellantGunController.set_status

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PropellantGunController.PropellantGunController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/PropellantGunController.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PropellantGunController.PropellantGunController.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PropellantGunController.PropellantGunController"
}

### PropellantGunController.PropellantGunController.tryActivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PropellantGunController.PropellantGunController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/PropellantGunController.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PropellantGunController.PropellantGunController.vehicleMechanicKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PropellantGunController.PropellantGunController"
}

### PropellantGunController.PropellantGunMechanicState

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

### PropellantGunController.PropellantGunMechanicState.currentCharge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PropellantGunController.PropellantGunMechanicState"
}

### PropellantGunController.PropellantGunMechanicState.currentStage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PropellantGunController.PropellantGunMechanicState"
}

### PropellantGunController.PropellantGunMechanicState.currentThreshold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PropellantGunController.PropellantGunMechanicState"
}

### PropellantGunController.PropellantGunMechanicState.fromComponentStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PropellantGunController.PropellantGunMechanicState", 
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

### PropellantGunController.PropellantGunMechanicState.getCurrentDamageFactor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PropellantGunController.PropellantGunMechanicState", 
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

### PropellantGunController.PropellantGunMechanicState.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PropellantGunController.PropellantGunMechanicState"
}

### PropellantGunController.PropellantGunMechanicState.isLastChargeStage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PropellantGunController.PropellantGunMechanicState"
}

### PropellantGunController.PropellantGunMechanicState.isLastStage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PropellantGunController.PropellantGunMechanicState"
}

### PropellantGunController.PropellantGunMechanicState.isMaxCharged

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PropellantGunController.PropellantGunMechanicState"
}

### PropellantGunController.PropellantGunMechanicState.isMaxOverCharged

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PropellantGunController.PropellantGunMechanicState"
}

### PropellantGunController.PropellantGunMechanicState.isOvercharge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PropellantGunController.PropellantGunMechanicState"
}

### PropellantGunController.PropellantGunMechanicState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PropellantGunController.PropellantGunMechanicState", 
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

### PropellantGunController.PropellantGunMechanicState.isUsableShell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PropellantGunController.PropellantGunMechanicState"
}

### PropellantGunController.PropellantGunMechanicState.lastShotCharge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PropellantGunController.PropellantGunMechanicState"
}

### PropellantGunController.PropellantGunMechanicState.lastShotTimestamp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PropellantGunController.PropellantGunMechanicState"
}

### PropellantGunController.PropellantGunMechanicState.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PropellantGunController.PropellantGunMechanicState"
}

### PropellantGunController.PropellantGunMechanicState.timeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PropellantGunController.PropellantGunMechanicState"
}

### PropellantGunController.ReprInjector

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

### PropellantGunController.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PropellantGunController.ReprInjector", 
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

### PropellantGunController.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PropellantGunController.ReprInjector", 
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

### PropellantGunController.VehicleDynamicComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "APPEARANCE_READY_STATE", 
    "EVENTS_PROPERTY_NAME", 
    "_VehicleDynamicComponent__appearanceReadyState", 
    "_VehicleDynamicComponent__initComponentAppearance", 
    "_VehicleDynamicComponent__initComponentAvatar", 
    "_VehicleDynamicComponent__isAppearanceReady", 
    "_VehicleDynamicComponent__isAvatarReady", 
    "_VehicleDynamicComponent__onAvatarReady", 
    "_VehicleDynamicComponent__processAppearanceReady", 
    "_collectComponentParams", 
    "_initComponent", 
    "_onAppearanceReady", 
    "_onAppearanceReset", 
    "_onAvatarReady", 
    "_onComponentAppearanceUpdate", 
    "_onComponentAvatarUpdate", 
    "_updateComponentAppearance", 
    "_updateComponentAvatar", 
    "isAppearanceReady", 
    "isComponentDestroyed", 
    "isObservedVehicle", 
    "isPlayerVehicle", 
    "lifeCycleEvents", 
    "onAppearanceComponentsReady", 
    "onAppearanceReady", 
    "onAppearanceReset", 
    "onDestroy", 
    "onLeaveWorld", 
    "onSiegeStateUpdated"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent", 
    "events_containers.components.life_cycle.interfaces.ILifeCycleComponent", 
    "events_handler.EventsQuery", 
    "events_containers.common.containers.listener.ContainersListener", 
    "vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic"
  ]
}

### PropellantGunController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PropellantGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PropellantGunController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PropellantGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PropellantGunController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PropellantGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PropellantGunController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PropellantGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PropellantGunController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PropellantGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "player"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PropellantGunController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PropellantGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleComponent"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/component_wrappers.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### PropellantGunController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PropellantGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PropellantGunController.VehicleDynamicComponent._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PropellantGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeDescriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PropellantGunController.VehicleDynamicComponent._initComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PropellantGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PropellantGunController.VehicleDynamicComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PropellantGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PropellantGunController.VehicleDynamicComponent._onAppearanceReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PropellantGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PropellantGunController.VehicleDynamicComponent._onAvatarReady

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PropellantGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "player"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PropellantGunController.VehicleDynamicComponent._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PropellantGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### PropellantGunController.VehicleDynamicComponent._onComponentAvatarUpdate

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PropellantGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "player"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PropellantGunController.VehicleDynamicComponent._updateComponentAppearance

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PropellantGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleComponent"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/component_wrappers.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### PropellantGunController.VehicleDynamicComponent._updateComponentAvatar

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PropellantGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleComponent"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/component_wrappers.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### PropellantGunController.VehicleDynamicComponent.isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PropellantGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PropellantGunController.VehicleDynamicComponent.isComponentDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PropellantGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PropellantGunController.VehicleDynamicComponent.isObservedVehicle

- Kind: method
- Signature: (self, player, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PropellantGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "player", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PropellantGunController.VehicleDynamicComponent.isPlayerVehicle

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PropellantGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "player"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PropellantGunController.VehicleDynamicComponent.lifeCycleEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PropellantGunController.VehicleDynamicComponent"
}

### PropellantGunController.VehicleDynamicComponent.onAppearanceComponentsReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PropellantGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PropellantGunController.VehicleDynamicComponent.onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PropellantGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PropellantGunController.VehicleDynamicComponent.onAppearanceReset

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PropellantGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleComponent"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/component_wrappers.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### PropellantGunController.VehicleDynamicComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PropellantGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PropellantGunController.VehicleDynamicComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PropellantGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_component.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PropellantGunController.VehicleDynamicComponent.onSiegeStateUpdated

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "PropellantGunController.VehicleDynamicComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleComponent"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/component_wrappers.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### PropellantGunController.VehicleMechanicCommand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ACTIVATE", 
    "ALTERNATIVE_ACTIVATE", 
    "CANCELLED", 
    "DEACTIVATE", 
    "MANUAL_RELOAD", 
    "PREPARING", 
    "SWITCH", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### PropellantGunController.VehicleMechanicKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "uniqueName"
  ], 
  "bases": [
    "items.vehicle_mechanics_types.VehicleMechanicKey"
  ]
}

### PropellantGunController.VehicleMechanicKey.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "PropellantGunController.VehicleMechanicKey"
}

### PropellantGunController.VehicleMechanicKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "ACCURACY_STACKS", 
    "AUTORELOADER_SURGE", 
    "AUTO_LOADER_GUN", 
    "AUTO_LOADER_GUN_BOOST", 
    "AUTO_SHOOT_GUN", 
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BATTLE_FURY", 
    "BUSTLE_FEED", 
    "CHARGEABLE_BURST", 
    "CHARGE_SHOT", 
    "COMBAT_THROTTLE", 
    "CONCENTRATION_MODE", 
    "CREST_MOVING", 
    "DAMAGE_MUTABLE", 
    "DUAL_ACCURACY", 
    "DUAL_GUN", 
    "EXTRA_SHOT_CLIP", 
    "HEATING_ZONES_GUN", 
    "HYDRAULIC_CHASSIS", 
    "HYDRAULIC_WHEELED_CHASSIS", 
    "IMPROVED_RAMMING", 
    "LOW_CHARGE_SHOT", 
    "MAGAZINE_GUN", 
    "OVERHEAT_GUN", 
    "OVERHEAT_STACKS", 
    "PILLBOX_SIEGE_MODE", 
    "POWER_MODE", 
    "PROPELLANT_GUN", 
    "RECHARGEABLE_NITRO", 
    "ROCKET_ACCELERATION", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "SIEGE_MODE", 
    "SIGHT_POINTER", 
    "STAGED_JET_BOOSTERS", 
    "STANCE_DANCE", 
    "STATIONARY_RELOAD", 
    "STUN", 
    "SUPPORT_WEAPON", 
    "TARGET_DESIGNATOR", 
    "TEMPERATURE_GUN", 
    "TRACK_WITHIN_TRACK", 
    "TURBOSHAFT_ENGINE", 
    "TWIN_GUN", 
    "WHEELED_DASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### PropellantGunController.createMechanicCommandsEvents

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

### PropellantGunController.createMechanicPrefabSpawner

- Kind: function
- Signature: (vehicle, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicle", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/vehicle_prefabs.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PropellantGunController.createPropellantStatesEvents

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

### PropellantGunController.eventHandler

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/events_handler.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PropellantGunController.getVehicleDescrMechanicParams

- Kind: function
- Signature: (vehicleDescriptor, mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleDescriptor", 
      "mechanicKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_helpers.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### PropellantGunController.ifPlayerVehicle

- Kind: function
- Signature: (method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "method"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/component_wrappers.py", 
    "first_line": 20, 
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

- PropellantGunController.IGunMechanicComponent — INHERITS → vehicles.components.component_interfaces.IVehicleGunSlotComponent (Runtime class __bases__)
- PropellantGunController.IGunMechanicComponent — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- PropellantGunController.IMechanicCommandsComponent — DECLARES_PROPERTY → PropellantGunController.IMechanicCommandsComponent.commandsEvents (Runtime property descriptor)
- PropellantGunController.IMechanicCommandsComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- PropellantGunController.IMechanicStatesComponent — DECLARES_METHOD → PropellantGunController.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- PropellantGunController.IMechanicStatesComponent — DECLARES_PROPERTY → PropellantGunController.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- PropellantGunController.IMechanicStatesComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- PropellantGunController.PropellantGunComponentParams — DECLARES_METHOD → PropellantGunController.PropellantGunComponentParams.fromMechanicParams (Runtime class dictionary)
- PropellantGunController.PropellantGunComponentParams — DECLARES_PROPERTY → PropellantGunController.PropellantGunComponentParams.chargePerSec (Runtime property descriptor)
- PropellantGunController.PropellantGunComponentParams — DECLARES_PROPERTY → PropellantGunController.PropellantGunComponentParams.dischargePerSec (Runtime property descriptor)
- PropellantGunController.PropellantGunComponentParams — DECLARES_PROPERTY → PropellantGunController.PropellantGunComponentParams.forbiddenShells (Runtime property descriptor)
- PropellantGunController.PropellantGunComponentParams — DECLARES_PROPERTY → PropellantGunController.PropellantGunComponentParams.maxCharge (Runtime property descriptor)
- PropellantGunController.PropellantGunComponentParams — DECLARES_PROPERTY → PropellantGunController.PropellantGunComponentParams.maxOvercharge (Runtime property descriptor)
- PropellantGunController.PropellantGunComponentParams — DECLARES_PROPERTY → PropellantGunController.PropellantGunComponentParams.stages (Runtime property descriptor)
- PropellantGunController.PropellantGunComponentParams — INHERITS → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunComponentParams (Runtime class __bases__)
- PropellantGunController.PropellantGunController — DECLARES_METHOD → PropellantGunController.PropellantGunController._PropellantGunController__updateMechanicState (Runtime class dictionary)
- PropellantGunController.PropellantGunController — DECLARES_METHOD → PropellantGunController.PropellantGunController._collectComponentParams (Runtime class dictionary)
- PropellantGunController.PropellantGunController — DECLARES_METHOD → PropellantGunController.PropellantGunController._onAppearanceReady (Runtime class dictionary)
- PropellantGunController.PropellantGunController — DECLARES_METHOD → PropellantGunController.PropellantGunController._onComponentAppearanceUpdate (Runtime class dictionary)
- PropellantGunController.PropellantGunController — DECLARES_METHOD → PropellantGunController.PropellantGunController.getComponentParams (Runtime class dictionary)
- PropellantGunController.PropellantGunController — DECLARES_METHOD → PropellantGunController.PropellantGunController.getMechanicState (Runtime class dictionary)
- PropellantGunController.PropellantGunController — DECLARES_METHOD → PropellantGunController.PropellantGunController.onCurrentShellChanged (Runtime class dictionary)
- PropellantGunController.PropellantGunController — DECLARES_METHOD → PropellantGunController.PropellantGunController.onDestroy (Runtime class dictionary)
- PropellantGunController.PropellantGunController — DECLARES_METHOD → PropellantGunController.PropellantGunController.set_status (Runtime class dictionary)
- PropellantGunController.PropellantGunController — DECLARES_METHOD → PropellantGunController.PropellantGunController.tryActivate (Runtime class dictionary)
- PropellantGunController.PropellantGunController — DECLARES_PROPERTY → PropellantGunController.PropellantGunController.commandsEvents (Runtime property descriptor)
- PropellantGunController.PropellantGunController — DECLARES_PROPERTY → PropellantGunController.PropellantGunController.statesEvents (Runtime property descriptor)
- PropellantGunController.PropellantGunController — DECLARES_PROPERTY → PropellantGunController.PropellantGunController.vehicleMechanicKey (Runtime property descriptor)
- PropellantGunController.PropellantGunController — INHERITS → vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- PropellantGunController.PropellantGunController — INHERITS → vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IGunMechanicComponent (Runtime class __bases__)
- PropellantGunController.PropellantGunController — INHERITS → vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent (Runtime class __bases__)
- PropellantGunController.PropellantGunController — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- PropellantGunController.PropellantGunMechanicState — DECLARES_METHOD → PropellantGunController.PropellantGunMechanicState.fromComponentStatus (Runtime class dictionary)
- PropellantGunController.PropellantGunMechanicState — DECLARES_METHOD → PropellantGunController.PropellantGunMechanicState.getCurrentDamageFactor (Runtime class dictionary)
- PropellantGunController.PropellantGunMechanicState — DECLARES_METHOD → PropellantGunController.PropellantGunMechanicState.isTransition (Runtime class dictionary)
- PropellantGunController.PropellantGunMechanicState — DECLARES_PROPERTY → PropellantGunController.PropellantGunMechanicState.currentCharge (Runtime property descriptor)
- PropellantGunController.PropellantGunMechanicState — DECLARES_PROPERTY → PropellantGunController.PropellantGunMechanicState.currentStage (Runtime property descriptor)
- PropellantGunController.PropellantGunMechanicState — DECLARES_PROPERTY → PropellantGunController.PropellantGunMechanicState.currentThreshold (Runtime property descriptor)
- PropellantGunController.PropellantGunMechanicState — DECLARES_PROPERTY → PropellantGunController.PropellantGunMechanicState.isAvailable (Runtime property descriptor)
- PropellantGunController.PropellantGunMechanicState — DECLARES_PROPERTY → PropellantGunController.PropellantGunMechanicState.isLastChargeStage (Runtime property descriptor)
- PropellantGunController.PropellantGunMechanicState — DECLARES_PROPERTY → PropellantGunController.PropellantGunMechanicState.isLastStage (Runtime property descriptor)
- PropellantGunController.PropellantGunMechanicState — DECLARES_PROPERTY → PropellantGunController.PropellantGunMechanicState.isMaxCharged (Runtime property descriptor)
- PropellantGunController.PropellantGunMechanicState — DECLARES_PROPERTY → PropellantGunController.PropellantGunMechanicState.isMaxOverCharged (Runtime property descriptor)
- PropellantGunController.PropellantGunMechanicState — DECLARES_PROPERTY → PropellantGunController.PropellantGunMechanicState.isOvercharge (Runtime property descriptor)
- PropellantGunController.PropellantGunMechanicState — DECLARES_PROPERTY → PropellantGunController.PropellantGunMechanicState.isUsableShell (Runtime property descriptor)
- PropellantGunController.PropellantGunMechanicState — DECLARES_PROPERTY → PropellantGunController.PropellantGunMechanicState.lastShotCharge (Runtime property descriptor)
- PropellantGunController.PropellantGunMechanicState — DECLARES_PROPERTY → PropellantGunController.PropellantGunMechanicState.lastShotTimestamp (Runtime property descriptor)
- PropellantGunController.PropellantGunMechanicState — DECLARES_PROPERTY → PropellantGunController.PropellantGunMechanicState.state (Runtime property descriptor)
- PropellantGunController.PropellantGunMechanicState — DECLARES_PROPERTY → PropellantGunController.PropellantGunMechanicState.timeLeft (Runtime property descriptor)
- PropellantGunController.PropellantGunMechanicState — INHERITS → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_interfaces.IPropellantGunMechanicState (Runtime class __bases__)
- PropellantGunController.ReprInjector — DECLARES_METHOD → PropellantGunController.ReprInjector.simple (Runtime class dictionary)
- PropellantGunController.ReprInjector — DECLARES_METHOD → PropellantGunController.ReprInjector.withParent (Runtime class dictionary)
- PropellantGunController.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- PropellantGunController.VehicleDynamicComponent — DECLARES_METHOD → PropellantGunController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- PropellantGunController.VehicleDynamicComponent — DECLARES_METHOD → PropellantGunController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- PropellantGunController.VehicleDynamicComponent — DECLARES_METHOD → PropellantGunController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- PropellantGunController.VehicleDynamicComponent — DECLARES_METHOD → PropellantGunController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- PropellantGunController.VehicleDynamicComponent — DECLARES_METHOD → PropellantGunController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- PropellantGunController.VehicleDynamicComponent — DECLARES_METHOD → PropellantGunController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- PropellantGunController.VehicleDynamicComponent — DECLARES_METHOD → PropellantGunController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- PropellantGunController.VehicleDynamicComponent — DECLARES_METHOD → PropellantGunController.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- PropellantGunController.VehicleDynamicComponent — DECLARES_METHOD → PropellantGunController.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- PropellantGunController.VehicleDynamicComponent — DECLARES_METHOD → PropellantGunController.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- PropellantGunController.VehicleDynamicComponent — DECLARES_METHOD → PropellantGunController.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- PropellantGunController.VehicleDynamicComponent — DECLARES_METHOD → PropellantGunController.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- PropellantGunController.VehicleDynamicComponent — DECLARES_METHOD → PropellantGunController.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- PropellantGunController.VehicleDynamicComponent — DECLARES_METHOD → PropellantGunController.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- PropellantGunController.VehicleDynamicComponent — DECLARES_METHOD → PropellantGunController.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- PropellantGunController.VehicleDynamicComponent — DECLARES_METHOD → PropellantGunController.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- PropellantGunController.VehicleDynamicComponent — DECLARES_METHOD → PropellantGunController.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- PropellantGunController.VehicleDynamicComponent — DECLARES_METHOD → PropellantGunController.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- PropellantGunController.VehicleDynamicComponent — DECLARES_METHOD → PropellantGunController.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- PropellantGunController.VehicleDynamicComponent — DECLARES_METHOD → PropellantGunController.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- PropellantGunController.VehicleDynamicComponent — DECLARES_METHOD → PropellantGunController.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- PropellantGunController.VehicleDynamicComponent — DECLARES_METHOD → PropellantGunController.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- PropellantGunController.VehicleDynamicComponent — DECLARES_METHOD → PropellantGunController.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- PropellantGunController.VehicleDynamicComponent — DECLARES_METHOD → PropellantGunController.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- PropellantGunController.VehicleDynamicComponent — DECLARES_METHOD → PropellantGunController.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- PropellantGunController.VehicleDynamicComponent — DECLARES_METHOD → PropellantGunController.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- PropellantGunController.VehicleDynamicComponent — DECLARES_PROPERTY → PropellantGunController.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- PropellantGunController.VehicleDynamicComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- PropellantGunController.VehicleDynamicComponent — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- PropellantGunController.VehicleDynamicComponent — INHERITS → events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- PropellantGunController.VehicleDynamicComponent — INHERITS → events_handler.EventsQuery (Runtime class __bases__)
- PropellantGunController.VehicleDynamicComponent — INHERITS → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- PropellantGunController.VehicleMechanicCommand — INHERITS → enum.Enum (Runtime class __bases__)
- PropellantGunController.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- PropellantGunController.VehicleMechanicKey — DECLARES_PROPERTY → PropellantGunController.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- PropellantGunController.VehicleMechanicKey — INHERITS → items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- PropellantGunController — EXPOSES_RUNTIME_INSTANCE → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunComponentParams (Instance found in module global namespace)
- PropellantGunController — EXPOSES_RUNTIME_INSTANCE → vehicles.mechanics.gun_mechanics.propellant_gun.mechanic_models.PropellantGunMechanicState (Instance found in module global namespace)
- PropellantGunController — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:30Z | runtime_introspection | Read-only REPL inventory: 90 symbols and 92 relationships.
