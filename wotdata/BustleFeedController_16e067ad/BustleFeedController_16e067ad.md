# BustleFeedController runtime API

- Module: BustleFeedController
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:51:03Z
- Symbols: 99
- Resources: 0

## Runtime symbols

### BustleFeedController

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BUSTLE_FEED_STATE", 
    "BUSTLE_FEED_SWITCH_ACCESS", 
    "BigWorld", 
    "BustleFeedAmmoState", 
    "BustleFeedComponentParams", 
    "BustleFeedController", 
    "BustleFeedState", 
    "DEFAULT_BUSTLE_FEED_PARAMS", 
    "IMechanicCommandsComponent", 
    "IMechanicComponent", 
    "IMechanicStatesComponent", 
    "PlayerVehicleInputPredicate", 
    "ReprInjector", 
    "ShotParams", 
    "VehicleDynamicComponent", 
    "VehicleMechanicCommand", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "absolute_import", 
    "createBustleFeedStatesEvents", 
    "createMechanicCommandsEvents", 
    "createMechanicPrefabSpawner", 
    "createMechanicSingleInput", 
    "division", 
    "eventHandler", 
    "getVehicleDescrMechanicParams", 
    "ifAppearanceReady", 
    "ifObservedVehicle", 
    "ifPlayerVehicle", 
    "typing", 
    "weakref"
  ]
}

### BustleFeedController.ARENA_PERIOD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

### BustleFeedController.BUSTLE_FEED_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ACTIVATION", 
    "ACTIVE", 
    "DEACTIVATION", 
    "INACTIVE", 
    "_STATE_TO_NAME", 
    "toString"
  ], 
  "bases": []
}

### BustleFeedController.BUSTLE_FEED_STATE.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BUSTLE_FEED_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 6332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BustleFeedController.BUSTLE_FEED_SWITCH_ACCESS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DISABLED", 
    "ENABLED", 
    "LOCKED", 
    "fromData", 
    "isDisabled", 
    "isLocked"
  ], 
  "bases": []
}

### BustleFeedController.BUSTLE_FEED_SWITCH_ACCESS.fromData

- Kind: method
- Signature: (isLocked=False, isDisabled=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BUSTLE_FEED_SWITCH_ACCESS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "isLocked", 
      "isDisabled"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "scripts/common/constants.py", 
    "first_line": 6342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BustleFeedController.BUSTLE_FEED_SWITCH_ACCESS.isDisabled

- Kind: method
- Signature: (status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BUSTLE_FEED_SWITCH_ACCESS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "status"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 6355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BustleFeedController.BUSTLE_FEED_SWITCH_ACCESS.isLocked

- Kind: method
- Signature: (status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BUSTLE_FEED_SWITCH_ACCESS", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "status"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 6351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BustleFeedController.BustleFeedAmmoState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_BustleFeedAmmoState__canChangeCurrentShell", 
    "canChangeVehicleSetting", 
    "getAmmoMode", 
    "getShellReloadTimes"
  ], 
  "bases": [
    "gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState"
  ]
}

### BustleFeedController.BustleFeedAmmoState._BustleFeedAmmoState__canChangeCurrentShell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedAmmoState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/bustle_feed/mechanic_models.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BustleFeedController.BustleFeedAmmoState.canChangeVehicleSetting

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedAmmoState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "code"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/bustle_feed/mechanic_models.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BustleFeedController.BustleFeedAmmoState.getAmmoMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedAmmoState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/bustle_feed/mechanic_models.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BustleFeedController.BustleFeedAmmoState.getShellReloadTimes

- Kind: method
- Signature: (self, currShell, shellChangeTime, shells)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedAmmoState", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "currShell", 
      "shellChangeTime", 
      "shells"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/bustle_feed/mechanic_models.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BustleFeedController.BustleFeedComponentParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "activationTime", 
    "fromMechanicParams", 
    "modifiedShells", 
    "shotReloadFactor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### BustleFeedController.BustleFeedComponentParams.activationTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BustleFeedController.BustleFeedComponentParams"
}

### BustleFeedController.BustleFeedComponentParams.fromMechanicParams

- Kind: method
- Signature: (cls, params, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedComponentParams", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "params", 
      "vehDescr"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/bustle_feed/mechanic_models.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BustleFeedController.BustleFeedComponentParams.modifiedShells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BustleFeedController.BustleFeedComponentParams"
}

### BustleFeedController.BustleFeedComponentParams.shotReloadFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BustleFeedController.BustleFeedComponentParams"
}

### BustleFeedController.BustleFeedController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_BustleFeedController__updateVehicleGunReloadTime", 
    "_INPUT_ACTION_NAME", 
    "_INPUT_PROFILE_NAME", 
    "_collectComponentParams", 
    "_onAppearanceReady", 
    "_onAvatarReady", 
    "_onComponentAppearanceUpdate", 
    "_onComponentAvatarUpdate", 
    "commandsEvents", 
    "getComponentParams", 
    "getMechanicState", 
    "getVariableStorageGO", 
    "onCollectAmmoStates", 
    "onCollectShotParams", 
    "onDestroy", 
    "onObserverVehicleDataUpdated", 
    "setVariableStorageGO", 
    "set_reloadStatus", 
    "set_status", 
    "startBustleReload", 
    "statesEvents", 
    "tryActivate", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "vehicles.components.vehicle_component.VehicleDynamicComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent", 
    "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent"
  ]
}

### BustleFeedController.BustleFeedController._BustleFeedController__updateVehicleGunReloadTime

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleComponent"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/component_wrappers.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### BustleFeedController.BustleFeedController._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "typeDescriptor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BustleFeedController.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BustleFeedController.BustleFeedController._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BustleFeedController.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BustleFeedController.BustleFeedController._onAvatarReady

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "player"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BustleFeedController.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BustleFeedController.BustleFeedController._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/client/BustleFeedController.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### BustleFeedController.BustleFeedController._onComponentAvatarUpdate

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "player"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BustleFeedController.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BustleFeedController.BustleFeedController.commandsEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BustleFeedController.BustleFeedController"
}

### BustleFeedController.BustleFeedController.getComponentParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BustleFeedController.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BustleFeedController.BustleFeedController.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BustleFeedController.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BustleFeedController.BustleFeedController.getVariableStorageGO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BustleFeedController.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BustleFeedController.BustleFeedController.onCollectAmmoStates

- Kind: method
- Signature: (self, ammoStates)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ammoStates"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BustleFeedController.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BustleFeedController.BustleFeedController.onCollectShotParams

- Kind: method
- Signature: (self, shotParamsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shotParamsList"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BustleFeedController.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BustleFeedController.BustleFeedController.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BustleFeedController.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BustleFeedController.BustleFeedController.onObserverVehicleDataUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BustleFeedController.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BustleFeedController.BustleFeedController.setVariableStorageGO

- Kind: method
- Signature: (self, go)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "go"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BustleFeedController.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BustleFeedController.BustleFeedController.set_reloadStatus

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/client/BustleFeedController.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### BustleFeedController.BustleFeedController.set_status

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/client/BustleFeedController.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### BustleFeedController.BustleFeedController.startBustleReload

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedController", 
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

### BustleFeedController.BustleFeedController.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BustleFeedController.BustleFeedController"
}

### BustleFeedController.BustleFeedController.tryActivate

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedController", 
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

### BustleFeedController.BustleFeedController.vehicleMechanicKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BustleFeedController.BustleFeedController"
}

### BustleFeedController.BustleFeedState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "isSwitchState", 
    "isTransition", 
    "progress", 
    "timeLeft"
  ], 
  "bases": [
    "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

### BustleFeedController.BustleFeedState.isSwitchState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/bustle_feed/mechanic_models.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BustleFeedController.BustleFeedState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.BustleFeedState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/bustle_feed/mechanic_models.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BustleFeedController.BustleFeedState.progress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BustleFeedController.BustleFeedState"
}

### BustleFeedController.BustleFeedState.timeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BustleFeedController.BustleFeedState"
}

### BustleFeedController.DEFAULT_BUSTLE_FEED_PARAMS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_BustleFeedComponentParams__activationTime", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_BustleFeedComponentParams__shotReloadFactor", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "_BustleFeedComponentParams__modifiedShells", 
      "type": "__builtin__.tuple"
    }
  ], 
  "class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedComponentParams"
}

### BustleFeedController.IMechanicCommandsComponent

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

### BustleFeedController.IMechanicCommandsComponent.commandsEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BustleFeedController.IMechanicCommandsComponent"
}

### BustleFeedController.IMechanicComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "vehicles.components.component_interfaces.IVehicleSlotComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic"
  ]
}

### BustleFeedController.IMechanicStatesComponent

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

### BustleFeedController.IMechanicStatesComponent.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.IMechanicStatesComponent", 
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

### BustleFeedController.IMechanicStatesComponent.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BustleFeedController.IMechanicStatesComponent"
}

### BustleFeedController.PlayerVehicleInputPredicate

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_hasBattleStarted"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### BustleFeedController.PlayerVehicleInputPredicate._hasBattleStarted

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.PlayerVehicleInputPredicate", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/BustleFeedController.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BustleFeedController.ReprInjector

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

### BustleFeedController.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.ReprInjector", 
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

### BustleFeedController.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.ReprInjector", 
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

### BustleFeedController.ShotParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "gunIndexDelayed", 
    "predictShooting", 
    "shellKindIdx", 
    "sourceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### BustleFeedController.VehicleDynamicComponent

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

### BustleFeedController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent", 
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

### BustleFeedController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent", 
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

### BustleFeedController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent", 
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

### BustleFeedController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent", 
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

### BustleFeedController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent", 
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

### BustleFeedController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent", 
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

### BustleFeedController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent", 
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

### BustleFeedController.VehicleDynamicComponent._collectComponentParams

- Kind: method
- Signature: (self, typeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent", 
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

### BustleFeedController.VehicleDynamicComponent._initComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent", 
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

### BustleFeedController.VehicleDynamicComponent._onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent", 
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

### BustleFeedController.VehicleDynamicComponent._onAppearanceReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent", 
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

### BustleFeedController.VehicleDynamicComponent._onAvatarReady

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent", 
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

### BustleFeedController.VehicleDynamicComponent._onComponentAppearanceUpdate

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent", 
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

### BustleFeedController.VehicleDynamicComponent._onComponentAvatarUpdate

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent", 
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

### BustleFeedController.VehicleDynamicComponent._updateComponentAppearance

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent", 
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

### BustleFeedController.VehicleDynamicComponent._updateComponentAvatar

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent", 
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

### BustleFeedController.VehicleDynamicComponent.isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent", 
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

### BustleFeedController.VehicleDynamicComponent.isComponentDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent", 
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

### BustleFeedController.VehicleDynamicComponent.isObservedVehicle

- Kind: method
- Signature: (self, player, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent", 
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

### BustleFeedController.VehicleDynamicComponent.isPlayerVehicle

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent", 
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

### BustleFeedController.VehicleDynamicComponent.lifeCycleEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BustleFeedController.VehicleDynamicComponent"
}

### BustleFeedController.VehicleDynamicComponent.onAppearanceComponentsReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent", 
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

### BustleFeedController.VehicleDynamicComponent.onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent", 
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

### BustleFeedController.VehicleDynamicComponent.onAppearanceReset

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent", 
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

### BustleFeedController.VehicleDynamicComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent", 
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

### BustleFeedController.VehicleDynamicComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent", 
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

### BustleFeedController.VehicleDynamicComponent.onSiegeStateUpdated

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BustleFeedController.VehicleDynamicComponent", 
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

### BustleFeedController.VehicleMechanicCommand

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

### BustleFeedController.VehicleMechanicKey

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

### BustleFeedController.VehicleMechanicKey.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "BustleFeedController.VehicleMechanicKey"
}

### BustleFeedController.VehicleMechanicKeys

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

### BustleFeedController.createBustleFeedStatesEvents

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

### BustleFeedController.createMechanicCommandsEvents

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

### BustleFeedController.createMechanicPrefabSpawner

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

### BustleFeedController.createMechanicSingleInput

- Kind: function
- Signature: (component, profileName, actionName, inputCallback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "component", 
      "profileName", 
      "actionName", 
      "inputCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_inputs/__init__.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BustleFeedController.eventHandler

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

### BustleFeedController.getVehicleDescrMechanicParams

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

### BustleFeedController.ifAppearanceReady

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
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BustleFeedController.ifObservedVehicle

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
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### BustleFeedController.ifPlayerVehicle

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

- BustleFeedController.BUSTLE_FEED_STATE — DECLARES_METHOD → BustleFeedController.BUSTLE_FEED_STATE.toString (Runtime class dictionary)
- BustleFeedController.BUSTLE_FEED_SWITCH_ACCESS — DECLARES_METHOD → BustleFeedController.BUSTLE_FEED_SWITCH_ACCESS.fromData (Runtime class dictionary)
- BustleFeedController.BUSTLE_FEED_SWITCH_ACCESS — DECLARES_METHOD → BustleFeedController.BUSTLE_FEED_SWITCH_ACCESS.isDisabled (Runtime class dictionary)
- BustleFeedController.BUSTLE_FEED_SWITCH_ACCESS — DECLARES_METHOD → BustleFeedController.BUSTLE_FEED_SWITCH_ACCESS.isLocked (Runtime class dictionary)
- BustleFeedController.BustleFeedAmmoState — DECLARES_METHOD → BustleFeedController.BustleFeedAmmoState._BustleFeedAmmoState__canChangeCurrentShell (Runtime class dictionary)
- BustleFeedController.BustleFeedAmmoState — DECLARES_METHOD → BustleFeedController.BustleFeedAmmoState.canChangeVehicleSetting (Runtime class dictionary)
- BustleFeedController.BustleFeedAmmoState — DECLARES_METHOD → BustleFeedController.BustleFeedAmmoState.getAmmoMode (Runtime class dictionary)
- BustleFeedController.BustleFeedAmmoState — DECLARES_METHOD → BustleFeedController.BustleFeedAmmoState.getShellReloadTimes (Runtime class dictionary)
- BustleFeedController.BustleFeedAmmoState — INHERITS → gui.battle_control.components_states.ammo.states.DefaultComponentAmmoState (Runtime class __bases__)
- BustleFeedController.BustleFeedComponentParams — DECLARES_METHOD → BustleFeedController.BustleFeedComponentParams.fromMechanicParams (Runtime class dictionary)
- BustleFeedController.BustleFeedComponentParams — DECLARES_PROPERTY → BustleFeedController.BustleFeedComponentParams.activationTime (Runtime property descriptor)
- BustleFeedController.BustleFeedComponentParams — DECLARES_PROPERTY → BustleFeedController.BustleFeedComponentParams.modifiedShells (Runtime property descriptor)
- BustleFeedController.BustleFeedComponentParams — DECLARES_PROPERTY → BustleFeedController.BustleFeedComponentParams.shotReloadFactor (Runtime property descriptor)
- BustleFeedController.BustleFeedComponentParams — INHERITS → __builtin__.object (Runtime class __bases__)
- BustleFeedController.BustleFeedController — DECLARES_METHOD → BustleFeedController.BustleFeedController._BustleFeedController__updateVehicleGunReloadTime (Runtime class dictionary)
- BustleFeedController.BustleFeedController — DECLARES_METHOD → BustleFeedController.BustleFeedController._collectComponentParams (Runtime class dictionary)
- BustleFeedController.BustleFeedController — DECLARES_METHOD → BustleFeedController.BustleFeedController._onAppearanceReady (Runtime class dictionary)
- BustleFeedController.BustleFeedController — DECLARES_METHOD → BustleFeedController.BustleFeedController._onAvatarReady (Runtime class dictionary)
- BustleFeedController.BustleFeedController — DECLARES_METHOD → BustleFeedController.BustleFeedController._onComponentAppearanceUpdate (Runtime class dictionary)
- BustleFeedController.BustleFeedController — DECLARES_METHOD → BustleFeedController.BustleFeedController._onComponentAvatarUpdate (Runtime class dictionary)
- BustleFeedController.BustleFeedController — DECLARES_METHOD → BustleFeedController.BustleFeedController.getComponentParams (Runtime class dictionary)
- BustleFeedController.BustleFeedController — DECLARES_METHOD → BustleFeedController.BustleFeedController.getMechanicState (Runtime class dictionary)
- BustleFeedController.BustleFeedController — DECLARES_METHOD → BustleFeedController.BustleFeedController.getVariableStorageGO (Runtime class dictionary)
- BustleFeedController.BustleFeedController — DECLARES_METHOD → BustleFeedController.BustleFeedController.onCollectAmmoStates (Runtime class dictionary)
- BustleFeedController.BustleFeedController — DECLARES_METHOD → BustleFeedController.BustleFeedController.onCollectShotParams (Runtime class dictionary)
- BustleFeedController.BustleFeedController — DECLARES_METHOD → BustleFeedController.BustleFeedController.onDestroy (Runtime class dictionary)
- BustleFeedController.BustleFeedController — DECLARES_METHOD → BustleFeedController.BustleFeedController.onObserverVehicleDataUpdated (Runtime class dictionary)
- BustleFeedController.BustleFeedController — DECLARES_METHOD → BustleFeedController.BustleFeedController.setVariableStorageGO (Runtime class dictionary)
- BustleFeedController.BustleFeedController — DECLARES_METHOD → BustleFeedController.BustleFeedController.set_reloadStatus (Runtime class dictionary)
- BustleFeedController.BustleFeedController — DECLARES_METHOD → BustleFeedController.BustleFeedController.set_status (Runtime class dictionary)
- BustleFeedController.BustleFeedController — DECLARES_METHOD → BustleFeedController.BustleFeedController.startBustleReload (Runtime class dictionary)
- BustleFeedController.BustleFeedController — DECLARES_METHOD → BustleFeedController.BustleFeedController.tryActivate (Runtime class dictionary)
- BustleFeedController.BustleFeedController — DECLARES_PROPERTY → BustleFeedController.BustleFeedController.commandsEvents (Runtime property descriptor)
- BustleFeedController.BustleFeedController — DECLARES_PROPERTY → BustleFeedController.BustleFeedController.statesEvents (Runtime property descriptor)
- BustleFeedController.BustleFeedController — DECLARES_PROPERTY → BustleFeedController.BustleFeedController.vehicleMechanicKey (Runtime property descriptor)
- BustleFeedController.BustleFeedController — INHERITS → vehicles.components.vehicle_component.VehicleDynamicComponent (Runtime class __bases__)
- BustleFeedController.BustleFeedController — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent (Runtime class __bases__)
- BustleFeedController.BustleFeedController — INHERITS → vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent (Runtime class __bases__)
- BustleFeedController.BustleFeedController — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent (Runtime class __bases__)
- BustleFeedController.BustleFeedState — DECLARES_METHOD → BustleFeedController.BustleFeedState.isSwitchState (Runtime class dictionary)
- BustleFeedController.BustleFeedState — DECLARES_METHOD → BustleFeedController.BustleFeedState.isTransition (Runtime class dictionary)
- BustleFeedController.BustleFeedState — DECLARES_PROPERTY → BustleFeedController.BustleFeedState.progress (Runtime property descriptor)
- BustleFeedController.BustleFeedState — DECLARES_PROPERTY → BustleFeedController.BustleFeedState.timeLeft (Runtime property descriptor)
- BustleFeedController.BustleFeedState — INHERITS → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedState (Runtime class __bases__)
- BustleFeedController.BustleFeedState — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- BustleFeedController.IMechanicCommandsComponent — DECLARES_PROPERTY → BustleFeedController.IMechanicCommandsComponent.commandsEvents (Runtime property descriptor)
- BustleFeedController.IMechanicCommandsComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- BustleFeedController.IMechanicComponent — INHERITS → vehicles.components.component_interfaces.IVehicleSlotComponent (Runtime class __bases__)
- BustleFeedController.IMechanicComponent — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- BustleFeedController.IMechanicStatesComponent — DECLARES_METHOD → BustleFeedController.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- BustleFeedController.IMechanicStatesComponent — DECLARES_PROPERTY → BustleFeedController.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- BustleFeedController.IMechanicStatesComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- BustleFeedController.PlayerVehicleInputPredicate — DECLARES_METHOD → BustleFeedController.PlayerVehicleInputPredicate._hasBattleStarted (Runtime class dictionary)
- BustleFeedController.PlayerVehicleInputPredicate — INHERITS → __builtin__.object (Runtime class __bases__)
- BustleFeedController.ReprInjector — DECLARES_METHOD → BustleFeedController.ReprInjector.simple (Runtime class dictionary)
- BustleFeedController.ReprInjector — DECLARES_METHOD → BustleFeedController.ReprInjector.withParent (Runtime class dictionary)
- BustleFeedController.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- BustleFeedController.ShotParams — INHERITS → __builtin__.object (Runtime class __bases__)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent._VehicleDynamicComponent__appearanceReadyState (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAppearance (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent._VehicleDynamicComponent__initComponentAvatar (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent._VehicleDynamicComponent__isAppearanceReady (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent._VehicleDynamicComponent__isAvatarReady (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent._VehicleDynamicComponent__onAvatarReady (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent._VehicleDynamicComponent__processAppearanceReady (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent._collectComponentParams (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent._initComponent (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent._onAppearanceReady (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent._onAppearanceReset (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent._onAvatarReady (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent._onComponentAppearanceUpdate (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent._onComponentAvatarUpdate (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent._updateComponentAppearance (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent._updateComponentAvatar (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent.isAppearanceReady (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent.isComponentDestroyed (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent.isObservedVehicle (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent.isPlayerVehicle (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent.onAppearanceComponentsReady (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent.onAppearanceReady (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent.onAppearanceReset (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent.onDestroy (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent.onLeaveWorld (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_METHOD → BustleFeedController.VehicleDynamicComponent.onSiegeStateUpdated (Runtime class dictionary)
- BustleFeedController.VehicleDynamicComponent — DECLARES_PROPERTY → BustleFeedController.VehicleDynamicComponent.lifeCycleEvents (Runtime property descriptor)
- BustleFeedController.VehicleDynamicComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- BustleFeedController.VehicleDynamicComponent — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- BustleFeedController.VehicleDynamicComponent — INHERITS → events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- BustleFeedController.VehicleDynamicComponent — INHERITS → events_handler.EventsQuery (Runtime class __bases__)
- BustleFeedController.VehicleDynamicComponent — INHERITS → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- BustleFeedController.VehicleMechanicCommand — INHERITS → enum.Enum (Runtime class __bases__)
- BustleFeedController.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- BustleFeedController.VehicleMechanicKey — DECLARES_PROPERTY → BustleFeedController.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- BustleFeedController.VehicleMechanicKey — INHERITS → items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- BustleFeedController — EXPOSES_RUNTIME_INSTANCE → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_models.BustleFeedComponentParams (Instance found in module global namespace)
- BustleFeedController — IMPORTS → BigWorld (Runtime module namespace reference)
- BustleFeedController — IMPORTS → typing (Runtime module namespace reference)
- BustleFeedController — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:51:03Z | runtime_introspection | Read-only REPL inventory: 99 symbols and 98 relationships.
