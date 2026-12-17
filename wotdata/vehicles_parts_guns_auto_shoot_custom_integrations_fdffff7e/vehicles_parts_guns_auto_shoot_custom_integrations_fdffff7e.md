# vehicles.parts.guns.auto_shoot.custom_integrations runtime API

- Module: vehicles.parts.guns.auto_shoot.custom_integrations
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:52Z
- Symbols: 29
- Resources: 0

## Runtime symbols

### vehicles.parts.guns.auto_shoot.custom_integrations

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "AutoShootCustomIntegrations", 
    "GunShootingCustomIntegrations", 
    "IAutoShootingListenerLogic", 
    "TRIGGER_TYPE", 
    "TriggersManager", 
    "_logger", 
    "absolute_import", 
    "eventHandler", 
    "ifPlayerVehicle", 
    "logging", 
    "notifyArenaVehicleShot", 
    "shakePlayerDynamicCamera"
  ]
}

### vehicles.parts.guns.auto_shoot.custom_integrations.AutoShootCustomIntegrations

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_AutoShootCustomIntegrations__processAvatarContinuousActivation", 
    "_AutoShootCustomIntegrations__processAvatarContinuousDeactivation", 
    "onContinuousBurstActivation", 
    "onContinuousBurstDeactivation", 
    "onContinuousBurstUpdate"
  ], 
  "bases": [
    "vehicles.parts.guns.common.custom_integrations.GunShootingCustomIntegrations", 
    "vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic"
  ]
}

### vehicles.parts.guns.auto_shoot.custom_integrations.AutoShootCustomIntegrations._AutoShootCustomIntegrations__processAvatarContinuousActivation

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.custom_integrations.AutoShootCustomIntegrations", 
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

### vehicles.parts.guns.auto_shoot.custom_integrations.AutoShootCustomIntegrations._AutoShootCustomIntegrations__processAvatarContinuousDeactivation

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.custom_integrations.AutoShootCustomIntegrations", 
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

### vehicles.parts.guns.auto_shoot.custom_integrations.AutoShootCustomIntegrations.onContinuousBurstActivation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.custom_integrations.AutoShootCustomIntegrations", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/custom_integrations.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.custom_integrations.AutoShootCustomIntegrations.onContinuousBurstDeactivation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.custom_integrations.AutoShootCustomIntegrations", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/custom_integrations.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.custom_integrations.AutoShootCustomIntegrations.onContinuousBurstUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.custom_integrations.AutoShootCustomIntegrations", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/custom_integrations.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_processAvatarSingleDiscreteShot", 
    "isAppearanceReady", 
    "isObservedVehicle", 
    "isPlayerVehicle", 
    "onAppearanceReady", 
    "onDiscreteShot", 
    "onEventsContainerDestroy", 
    "onMultiShot"
  ], 
  "bases": [
    "events_containers.common.containers.listener.ContainersListener", 
    "vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic"
  ]
}

### vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations._processAvatarSingleDiscreteShot

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations", 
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

### vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations.isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/common/custom_integrations.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations.isObservedVehicle

- Kind: method
- Signature: (self, player, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "player", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/common/custom_integrations.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations.isPlayerVehicle

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "player"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/common/custom_integrations.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations.onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/common/custom_integrations.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations.onDiscreteShot

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations", 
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

### vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations.onEventsContainerDestroy

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "events"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/common/custom_integrations.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations.onMultiShot

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations", 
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

### vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "onBurstActivation", 
    "onBurstDeactivation", 
    "onContinuousBurstActivation", 
    "onContinuousBurstDeactivation", 
    "onContinuousBurstUpdate", 
    "onShotRateUpdate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic.onBurstActivation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/guns_interfaces.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic.onBurstDeactivation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/guns_interfaces.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic.onContinuousBurstActivation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/guns_interfaces.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic.onContinuousBurstDeactivation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/guns_interfaces.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic.onContinuousBurstUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/guns_interfaces.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic.onShotRateUpdate

- Kind: method
- Signature: (self, rate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/auto_shoot/guns_interfaces.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.custom_integrations.TRIGGER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "AIM", 
    "AIM_AT_VEHICLE", 
    "AREA", 
    "AUTO_AIM_AT_VEHICLE", 
    "CTRL_MODE_CHANGE", 
    "CURRENT_VEHICLE_AREA", 
    "PLAYER_CONTINUOUS_BURST_START", 
    "PLAYER_CONTINUOUS_BURST_STOP", 
    "PLAYER_DETECT_ENEMY", 
    "PLAYER_DEVICE_CRITICAL", 
    "PLAYER_DISCRETE_SHOOT", 
    "PLAYER_ENTER_SPG_SNIPER_MODE", 
    "PLAYER_ENTER_SPG_STRATEGIC_MODE", 
    "PLAYER_LEAVE_SPG_MODE", 
    "PLAYER_MOVE", 
    "PLAYER_RECEIVE_DAMAGE", 
    "PLAYER_SHOT_HIT", 
    "PLAYER_SHOT_MISSED", 
    "PLAYER_TANKMAN_SHOOTED", 
    "PLAYER_USED_AOE_EQUIPMENT", 
    "PLAYER_VEHICLE_IN_FIRE", 
    "PLAYER_VEHICLE_OBSERVED", 
    "PLAYER_VEHICLE_ON_SOFT_TERRAIN", 
    "PLAYER_VEHICLE_TRACKS_DAMAGED", 
    "SHOW_TRACER", 
    "SIXTH_SENSE", 
    "SNIPER_MODE", 
    "STUN", 
    "VEHICLE_DESTROYED", 
    "VEHICLE_VISUAL_VISIBILITY_CHANGED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.parts.guns.auto_shoot.custom_integrations._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### vehicles.parts.guns.auto_shoot.custom_integrations.eventHandler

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

### vehicles.parts.guns.auto_shoot.custom_integrations.ifPlayerVehicle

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

### vehicles.parts.guns.auto_shoot.custom_integrations.notifyArenaVehicleShot

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/shooting_helpers.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.auto_shoot.custom_integrations.shakePlayerDynamicCamera

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "vehicle", 
      "gunInstallationSlot", 
      "shakeReason", 
      "gunNodeName", 
      "gunFireNodeName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "Gun", 
      "HP_gunFire"
    ], 
    "filename": "scripts/client/vehicle_systems/shake_helpers.py", 
    "first_line": 17, 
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

- vehicles.parts.guns.auto_shoot.custom_integrations.AutoShootCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.custom_integrations.AutoShootCustomIntegrations._AutoShootCustomIntegrations__processAvatarContinuousActivation (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.custom_integrations.AutoShootCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.custom_integrations.AutoShootCustomIntegrations._AutoShootCustomIntegrations__processAvatarContinuousDeactivation (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.custom_integrations.AutoShootCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.custom_integrations.AutoShootCustomIntegrations.onContinuousBurstActivation (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.custom_integrations.AutoShootCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.custom_integrations.AutoShootCustomIntegrations.onContinuousBurstDeactivation (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.custom_integrations.AutoShootCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.custom_integrations.AutoShootCustomIntegrations.onContinuousBurstUpdate (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.custom_integrations.AutoShootCustomIntegrations — INHERITS → vehicles.parts.guns.auto_shoot.guns_interfaces.IAutoShootingListenerLogic (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.custom_integrations.AutoShootCustomIntegrations — INHERITS → vehicles.parts.guns.common.custom_integrations.GunShootingCustomIntegrations (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations._processAvatarSingleDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations.isAppearanceReady (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations.isObservedVehicle (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations.isPlayerVehicle (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations.onAppearanceReady (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations.onDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations.onEventsContainerDestroy (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations.onMultiShot (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.custom_integrations.GunShootingCustomIntegrations — INHERITS → vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic.onBurstActivation (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic.onBurstDeactivation (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic.onContinuousBurstActivation (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic.onContinuousBurstDeactivation (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic.onContinuousBurstUpdate (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic — DECLARES_METHOD → vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic.onShotRateUpdate (Runtime class dictionary)
- vehicles.parts.guns.auto_shoot.custom_integrations.IAutoShootingListenerLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.custom_integrations.TRIGGER_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.parts.guns.auto_shoot.custom_integrations — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- vehicles.parts.guns.auto_shoot.custom_integrations — IMPORTS → TriggersManager (Runtime module namespace reference)
- vehicles.parts.guns.auto_shoot.custom_integrations — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:52Z | runtime_introspection | Read-only REPL inventory: 29 symbols and 28 relationships.
