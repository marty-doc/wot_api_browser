# vehicles.parts.guns.common.custom_integrations runtime API

- Module: vehicles.parts.guns.common.custom_integrations
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:53Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### vehicles.parts.guns.common.custom_integrations

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ContainersListener", 
    "GunShootingCustomIntegrations", 
    "IGunShootingListenerLogic", 
    "ShakeReason", 
    "TRIGGER_TYPE", 
    "TriggersManager", 
    "_logger", 
    "absolute_import", 
    "eventHandler", 
    "ifAppearanceReady", 
    "ifPlayerVehicle", 
    "logging", 
    "processVehicleDiscreteShots", 
    "shakeMultiGunPlayerDynamicCamera", 
    "shakeMultiGunsPlayerDynamicCamera", 
    "typing", 
    "weakref"
  ]
}

### vehicles.parts.guns.common.custom_integrations.ContainersListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "lateSubscribeTo", 
    "subscribeTo"
  ], 
  "bases": [
    "events_handler.EventsHandler", 
    "events_containers.common.containers.interfaces.IClientEventsContainerListener"
  ]
}

### vehicles.parts.guns.common.custom_integrations.ContainersListener.lateSubscribeTo

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.custom_integrations.ContainersListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "events"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/containers/listener.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.common.custom_integrations.ContainersListener.subscribeTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.custom_integrations.ContainersListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "events", 
      "raiseException"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/events_containers/common/containers/listener.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.common.custom_integrations.GunShootingCustomIntegrations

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

### vehicles.parts.guns.common.custom_integrations.GunShootingCustomIntegrations._processAvatarSingleDiscreteShot

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.custom_integrations.GunShootingCustomIntegrations", 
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

### vehicles.parts.guns.common.custom_integrations.GunShootingCustomIntegrations.isAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.custom_integrations.GunShootingCustomIntegrations", 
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

### vehicles.parts.guns.common.custom_integrations.GunShootingCustomIntegrations.isObservedVehicle

- Kind: method
- Signature: (self, player, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.custom_integrations.GunShootingCustomIntegrations", 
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

### vehicles.parts.guns.common.custom_integrations.GunShootingCustomIntegrations.isPlayerVehicle

- Kind: method
- Signature: (self, player)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.custom_integrations.GunShootingCustomIntegrations", 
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

### vehicles.parts.guns.common.custom_integrations.GunShootingCustomIntegrations.onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.custom_integrations.GunShootingCustomIntegrations", 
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

### vehicles.parts.guns.common.custom_integrations.GunShootingCustomIntegrations.onDiscreteShot

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.custom_integrations.GunShootingCustomIntegrations", 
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

### vehicles.parts.guns.common.custom_integrations.GunShootingCustomIntegrations.onEventsContainerDestroy

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.custom_integrations.GunShootingCustomIntegrations", 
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

### vehicles.parts.guns.common.custom_integrations.GunShootingCustomIntegrations.onMultiShot

- Kind: method
- Signature: (vehicleComponent, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.custom_integrations.GunShootingCustomIntegrations", 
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

### vehicles.parts.guns.common.custom_integrations.IGunShootingListenerLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "onAppearanceReady", 
    "onDiscreteShot", 
    "onMultiShot"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.parts.guns.common.custom_integrations.IGunShootingListenerLogic.onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.custom_integrations.IGunShootingListenerLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/common/guns_interfaces.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.common.custom_integrations.IGunShootingListenerLogic.onDiscreteShot

- Kind: method
- Signature: (self, gunIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.custom_integrations.IGunShootingListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gunIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/common/guns_interfaces.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.common.custom_integrations.IGunShootingListenerLogic.onMultiShot

- Kind: method
- Signature: (self, gunIndexes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.parts.guns.common.custom_integrations.IGunShootingListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gunIndexes"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/parts/guns/common/guns_interfaces.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.common.custom_integrations.ShakeReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "HIT", 
    "HIT_NO_DAMAGE", 
    "OWN_SHOT", 
    "OWN_SHOT_DELAYED", 
    "SPLASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.parts.guns.common.custom_integrations.TRIGGER_TYPE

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

### vehicles.parts.guns.common.custom_integrations._logger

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

### vehicles.parts.guns.common.custom_integrations.eventHandler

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

### vehicles.parts.guns.common.custom_integrations.ifAppearanceReady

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

### vehicles.parts.guns.common.custom_integrations.ifPlayerVehicle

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

### vehicles.parts.guns.common.custom_integrations.processVehicleDiscreteShots

- Kind: function
- Signature: (vehicle, gunInstallationSlot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicle", 
      "gunInstallationSlot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/shooting_helpers.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.common.custom_integrations.shakeMultiGunPlayerDynamicCamera

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "vehicle", 
      "gunInstallationSlot", 
      "gunIndex", 
      "shakeReason"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/vehicle_systems/shake_helpers.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.parts.guns.common.custom_integrations.shakeMultiGunsPlayerDynamicCamera

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "vehicle", 
      "gunInstallationSlot", 
      "gunIndexes", 
      "shakeReason"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/vehicle_systems/shake_helpers.py", 
    "first_line": 48, 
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

- vehicles.parts.guns.common.custom_integrations.ContainersListener — DECLARES_METHOD → vehicles.parts.guns.common.custom_integrations.ContainersListener.lateSubscribeTo (Runtime class dictionary)
- vehicles.parts.guns.common.custom_integrations.ContainersListener — DECLARES_METHOD → vehicles.parts.guns.common.custom_integrations.ContainersListener.subscribeTo (Runtime class dictionary)
- vehicles.parts.guns.common.custom_integrations.ContainersListener — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- vehicles.parts.guns.common.custom_integrations.ContainersListener — INHERITS → events_handler.EventsHandler (Runtime class __bases__)
- vehicles.parts.guns.common.custom_integrations.GunShootingCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.common.custom_integrations.GunShootingCustomIntegrations._processAvatarSingleDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.common.custom_integrations.GunShootingCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.common.custom_integrations.GunShootingCustomIntegrations.isAppearanceReady (Runtime class dictionary)
- vehicles.parts.guns.common.custom_integrations.GunShootingCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.common.custom_integrations.GunShootingCustomIntegrations.isObservedVehicle (Runtime class dictionary)
- vehicles.parts.guns.common.custom_integrations.GunShootingCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.common.custom_integrations.GunShootingCustomIntegrations.isPlayerVehicle (Runtime class dictionary)
- vehicles.parts.guns.common.custom_integrations.GunShootingCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.common.custom_integrations.GunShootingCustomIntegrations.onAppearanceReady (Runtime class dictionary)
- vehicles.parts.guns.common.custom_integrations.GunShootingCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.common.custom_integrations.GunShootingCustomIntegrations.onDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.common.custom_integrations.GunShootingCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.common.custom_integrations.GunShootingCustomIntegrations.onEventsContainerDestroy (Runtime class dictionary)
- vehicles.parts.guns.common.custom_integrations.GunShootingCustomIntegrations — DECLARES_METHOD → vehicles.parts.guns.common.custom_integrations.GunShootingCustomIntegrations.onMultiShot (Runtime class dictionary)
- vehicles.parts.guns.common.custom_integrations.GunShootingCustomIntegrations — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- vehicles.parts.guns.common.custom_integrations.GunShootingCustomIntegrations — INHERITS → vehicles.parts.guns.common.guns_interfaces.IGunShootingListenerLogic (Runtime class __bases__)
- vehicles.parts.guns.common.custom_integrations.IGunShootingListenerLogic — DECLARES_METHOD → vehicles.parts.guns.common.custom_integrations.IGunShootingListenerLogic.onAppearanceReady (Runtime class dictionary)
- vehicles.parts.guns.common.custom_integrations.IGunShootingListenerLogic — DECLARES_METHOD → vehicles.parts.guns.common.custom_integrations.IGunShootingListenerLogic.onDiscreteShot (Runtime class dictionary)
- vehicles.parts.guns.common.custom_integrations.IGunShootingListenerLogic — DECLARES_METHOD → vehicles.parts.guns.common.custom_integrations.IGunShootingListenerLogic.onMultiShot (Runtime class dictionary)
- vehicles.parts.guns.common.custom_integrations.IGunShootingListenerLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.parts.guns.common.custom_integrations.ShakeReason — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.parts.guns.common.custom_integrations.TRIGGER_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.parts.guns.common.custom_integrations — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- vehicles.parts.guns.common.custom_integrations — IMPORTS → TriggersManager (Runtime module namespace reference)
- vehicles.parts.guns.common.custom_integrations — IMPORTS → logging (Runtime module namespace reference)
- vehicles.parts.guns.common.custom_integrations — IMPORTS → typing (Runtime module namespace reference)
- vehicles.parts.guns.common.custom_integrations — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:53Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 25 relationships.
