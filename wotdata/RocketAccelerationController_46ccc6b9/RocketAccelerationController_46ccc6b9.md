# RocketAccelerationController runtime API

- Module: RocketAccelerationController
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:04Z
- Symbols: 36
- Resources: 0

## Runtime symbols

### RocketAccelerationController

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "Event", 
    "ILifeCycleComponent", 
    "IMechanicComponent", 
    "List", 
    "ROCKET_ACCELERATION_STATE", 
    "ReprInjector", 
    "RocketAccelerationController", 
    "VehicleMechanicKey", 
    "VehicleMechanicKeys", 
    "_DEFAULT_OUTFIT", 
    "_logger", 
    "absolute_import", 
    "createComponentLifeCycleEvents", 
    "loadAppearancePrefab", 
    "logging", 
    "noexcept", 
    "partial", 
    "typing"
  ]
}

### RocketAccelerationController.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### RocketAccelerationController.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RocketAccelerationController.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### RocketAccelerationController.ILifeCycleComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getComponentParams", 
    "lifeCycleEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### RocketAccelerationController.ILifeCycleComponent.getComponentParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RocketAccelerationController.ILifeCycleComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/components/life_cycle/interfaces.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### RocketAccelerationController.ILifeCycleComponent.lifeCycleEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "RocketAccelerationController.ILifeCycleComponent"
}

### RocketAccelerationController.IMechanicComponent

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

### RocketAccelerationController.List

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### RocketAccelerationController.ROCKET_ACCELERATION_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ACTIVE", 
    "DEPLOYING", 
    "DISABLED", 
    "EMPTY", 
    "NOT_RUNNING", 
    "PREPARING", 
    "READY", 
    "toString"
  ], 
  "bases": []
}

### RocketAccelerationController.ROCKET_ACCELERATION_STATE.toString

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RocketAccelerationController.ROCKET_ACCELERATION_STATE", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### RocketAccelerationController.ReprInjector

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

### RocketAccelerationController.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RocketAccelerationController.ReprInjector", 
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

### RocketAccelerationController.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RocketAccelerationController.ReprInjector", 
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

### RocketAccelerationController.RocketAccelerationController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_RocketAccelerationController__initAppearance", 
    "_RocketAccelerationController__onLoaded", 
    "_RocketAccelerationController__tryUpdatePrefab", 
    "cleanup", 
    "lifeCycleEvents", 
    "onDestroy", 
    "onLeaveWorld", 
    "sendStateToAllSubscribers", 
    "set_stateStatus", 
    "subscribe", 
    "tryActivate", 
    "unsubscribe", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent", 
    "events_containers.components.life_cycle.interfaces.ILifeCycleComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent"
  ]
}

### RocketAccelerationController.RocketAccelerationController._RocketAccelerationController__initAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RocketAccelerationController.RocketAccelerationController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/RocketAccelerationController.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### RocketAccelerationController.RocketAccelerationController._RocketAccelerationController__onLoaded

- Kind: method
- Signature: (self, path, root, _, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RocketAccelerationController.RocketAccelerationController", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "path", 
      "root", 
      "_", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/RocketAccelerationController.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### RocketAccelerationController.RocketAccelerationController._RocketAccelerationController__tryUpdatePrefab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RocketAccelerationController.RocketAccelerationController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/RocketAccelerationController.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### RocketAccelerationController.RocketAccelerationController.cleanup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RocketAccelerationController.RocketAccelerationController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/RocketAccelerationController.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### RocketAccelerationController.RocketAccelerationController.lifeCycleEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "RocketAccelerationController.RocketAccelerationController"
}

### RocketAccelerationController.RocketAccelerationController.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RocketAccelerationController.RocketAccelerationController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/RocketAccelerationController.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### RocketAccelerationController.RocketAccelerationController.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RocketAccelerationController.RocketAccelerationController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/RocketAccelerationController.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### RocketAccelerationController.RocketAccelerationController.sendStateToAllSubscribers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RocketAccelerationController.RocketAccelerationController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/RocketAccelerationController.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### RocketAccelerationController.RocketAccelerationController.set_stateStatus

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RocketAccelerationController.RocketAccelerationController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### RocketAccelerationController.RocketAccelerationController.subscribe

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RocketAccelerationController.RocketAccelerationController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "tryActivateCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/RocketAccelerationController.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### RocketAccelerationController.RocketAccelerationController.tryActivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RocketAccelerationController.RocketAccelerationController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/RocketAccelerationController.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### RocketAccelerationController.RocketAccelerationController.unsubscribe

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "RocketAccelerationController.RocketAccelerationController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "tryActivateCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/RocketAccelerationController.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### RocketAccelerationController.RocketAccelerationController.vehicleMechanicKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "RocketAccelerationController.RocketAccelerationController"
}

### RocketAccelerationController.VehicleMechanicKey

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

### RocketAccelerationController.VehicleMechanicKey.uniqueName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "RocketAccelerationController.VehicleMechanicKey"
}

### RocketAccelerationController.VehicleMechanicKeys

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

### RocketAccelerationController._DEFAULT_OUTFIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### RocketAccelerationController._logger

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

### RocketAccelerationController.createComponentLifeCycleEvents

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

### RocketAccelerationController.loadAppearancePrefab

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "prefab", 
      "appearance", 
      "postLoadCallback", 
      "removeOnDeath"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/vehicle_systems/model_assembler.py", 
    "first_line": 1185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### RocketAccelerationController.noexcept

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
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### RocketAccelerationController.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- RocketAccelerationController.Event — DECLARES_METHOD → RocketAccelerationController.Event.clear (Runtime class dictionary)
- RocketAccelerationController.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- RocketAccelerationController.ILifeCycleComponent — DECLARES_METHOD → RocketAccelerationController.ILifeCycleComponent.getComponentParams (Runtime class dictionary)
- RocketAccelerationController.ILifeCycleComponent — DECLARES_PROPERTY → RocketAccelerationController.ILifeCycleComponent.lifeCycleEvents (Runtime property descriptor)
- RocketAccelerationController.ILifeCycleComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- RocketAccelerationController.IMechanicComponent — INHERITS → vehicles.components.component_interfaces.IVehicleSlotComponent (Runtime class __bases__)
- RocketAccelerationController.IMechanicComponent — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- RocketAccelerationController.List — INHERITS → __builtin__.list (Runtime class __bases__)
- RocketAccelerationController.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- RocketAccelerationController.ROCKET_ACCELERATION_STATE — DECLARES_METHOD → RocketAccelerationController.ROCKET_ACCELERATION_STATE.toString (Runtime class dictionary)
- RocketAccelerationController.ReprInjector — DECLARES_METHOD → RocketAccelerationController.ReprInjector.simple (Runtime class dictionary)
- RocketAccelerationController.ReprInjector — DECLARES_METHOD → RocketAccelerationController.ReprInjector.withParent (Runtime class dictionary)
- RocketAccelerationController.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- RocketAccelerationController.RocketAccelerationController — DECLARES_METHOD → RocketAccelerationController.RocketAccelerationController._RocketAccelerationController__initAppearance (Runtime class dictionary)
- RocketAccelerationController.RocketAccelerationController — DECLARES_METHOD → RocketAccelerationController.RocketAccelerationController._RocketAccelerationController__onLoaded (Runtime class dictionary)
- RocketAccelerationController.RocketAccelerationController — DECLARES_METHOD → RocketAccelerationController.RocketAccelerationController._RocketAccelerationController__tryUpdatePrefab (Runtime class dictionary)
- RocketAccelerationController.RocketAccelerationController — DECLARES_METHOD → RocketAccelerationController.RocketAccelerationController.cleanup (Runtime class dictionary)
- RocketAccelerationController.RocketAccelerationController — DECLARES_METHOD → RocketAccelerationController.RocketAccelerationController.onDestroy (Runtime class dictionary)
- RocketAccelerationController.RocketAccelerationController — DECLARES_METHOD → RocketAccelerationController.RocketAccelerationController.onLeaveWorld (Runtime class dictionary)
- RocketAccelerationController.RocketAccelerationController — DECLARES_METHOD → RocketAccelerationController.RocketAccelerationController.sendStateToAllSubscribers (Runtime class dictionary)
- RocketAccelerationController.RocketAccelerationController — DECLARES_METHOD → RocketAccelerationController.RocketAccelerationController.set_stateStatus (Runtime class dictionary)
- RocketAccelerationController.RocketAccelerationController — DECLARES_METHOD → RocketAccelerationController.RocketAccelerationController.subscribe (Runtime class dictionary)
- RocketAccelerationController.RocketAccelerationController — DECLARES_METHOD → RocketAccelerationController.RocketAccelerationController.tryActivate (Runtime class dictionary)
- RocketAccelerationController.RocketAccelerationController — DECLARES_METHOD → RocketAccelerationController.RocketAccelerationController.unsubscribe (Runtime class dictionary)
- RocketAccelerationController.RocketAccelerationController — DECLARES_PROPERTY → RocketAccelerationController.RocketAccelerationController.lifeCycleEvents (Runtime property descriptor)
- RocketAccelerationController.RocketAccelerationController — DECLARES_PROPERTY → RocketAccelerationController.RocketAccelerationController.vehicleMechanicKey (Runtime property descriptor)
- RocketAccelerationController.RocketAccelerationController — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- RocketAccelerationController.RocketAccelerationController — INHERITS → events_containers.components.life_cycle.interfaces.ILifeCycleComponent (Runtime class __bases__)
- RocketAccelerationController.RocketAccelerationController — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent (Runtime class __bases__)
- RocketAccelerationController.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- RocketAccelerationController.VehicleMechanicKey — DECLARES_PROPERTY → RocketAccelerationController.VehicleMechanicKey.uniqueName (Runtime property descriptor)
- RocketAccelerationController.VehicleMechanicKey — INHERITS → items.vehicle_mechanics_types.VehicleMechanicKey (Runtime class __bases__)
- RocketAccelerationController.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- RocketAccelerationController — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- RocketAccelerationController — IMPORTS → BigWorld (Runtime module namespace reference)
- RocketAccelerationController — IMPORTS → CGF (Runtime module namespace reference)
- RocketAccelerationController — IMPORTS → logging (Runtime module namespace reference)
- RocketAccelerationController — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:04Z | runtime_introspection | Read-only REPL inventory: 36 symbols and 38 relationships.
