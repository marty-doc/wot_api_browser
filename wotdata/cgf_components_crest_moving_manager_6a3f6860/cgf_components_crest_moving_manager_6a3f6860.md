# cgf_components.crest_moving_manager runtime API

- Module: cgf_components.crest_moving_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:51:31Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### cgf_components.crest_moving_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "CGF", 
    "CREST_MOVING_STATE", 
    "CrestMovingEffectsComponent", 
    "CrestMovingEffectsSystem", 
    "TYPE_CHECKING", 
    "VehicleMechanicKeys", 
    "VehiclesTrackingWatcher", 
    "_logger", 
    "absolute_import", 
    "getVehicleEntityByVehicleGameObject", 
    "logging"
  ]
}

### cgf_components.crest_moving_manager.CREST_MOVING_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "RUNNING_DOWN", 
    "RUNNING_UP", 
    "STOPPED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "isRunning"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### cgf_components.crest_moving_manager.CREST_MOVING_STATE.isRunning

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.crest_moving_manager.CREST_MOVING_STATE"
}

### cgf_components.crest_moving_manager.CrestMovingEffectsComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "onMechanicComponentCatching", 
    "onMechanicComponentReleasing", 
    "onStateTransition", 
    "soundMoveDown", 
    "soundMoveUp", 
    "soundStopDown", 
    "soundStopUp"
  ], 
  "bases": [
    "events_containers.common.containers.listener.ContainersListener", 
    "vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

### cgf_components.crest_moving_manager.CrestMovingEffectsComponent.onMechanicComponentCatching

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.crest_moving_manager.CrestMovingEffectsComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/crest_moving_effects_component.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.crest_moving_manager.CrestMovingEffectsComponent.onMechanicComponentReleasing

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.crest_moving_manager.CrestMovingEffectsComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/crest_moving_effects_component.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.crest_moving_manager.CrestMovingEffectsComponent.onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.crest_moving_manager.CrestMovingEffectsComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevState", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/crest_moving_effects_component.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.crest_moving_manager.CrestMovingEffectsSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "EffectsActivated", 
    "EffectsDeactivated", 
    "Reactions", 
    "_CrestMovingEffectsSystem__onStateChanged", 
    "_CrestMovingEffectsSystem__startMoving", 
    "_CrestMovingEffectsSystem__stopActiveSound", 
    "update"
  ], 
  "bases": [
    "CGF.System", 
    "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher"
  ]
}

### cgf_components.crest_moving_manager.CrestMovingEffectsSystem._CrestMovingEffectsSystem__onStateChanged

- Kind: method
- Signature: (self, effectsComponent, previousState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.crest_moving_manager.CrestMovingEffectsSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "effectsComponent", 
      "previousState", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/crest_moving_manager.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.crest_moving_manager.CrestMovingEffectsSystem._CrestMovingEffectsSystem__startMoving

- Kind: method
- Signature: (self, effectsComponent, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.crest_moving_manager.CrestMovingEffectsSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "effectsComponent", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/crest_moving_manager.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.crest_moving_manager.CrestMovingEffectsSystem._CrestMovingEffectsSystem__stopActiveSound

- Kind: method
- Signature: (self, effectsComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.crest_moving_manager.CrestMovingEffectsSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "effectsComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/crest_moving_manager.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.crest_moving_manager.CrestMovingEffectsSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.crest_moving_manager.CrestMovingEffectsSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_components/crest_moving_manager.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.crest_moving_manager.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### cgf_components.crest_moving_manager.VehicleMechanicKeys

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

### cgf_components.crest_moving_manager.VehiclesTrackingWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getVehiclesTrackingCtrl", 
    "startCurrentVehicleMechanicsTracking", 
    "startVehicleMechanicsTracking", 
    "stopCurrentVehicleMechanicsTracking", 
    "stopVehicleMechanicsTracking"
  ], 
  "bases": [
    "gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingWatcher"
  ]
}

### cgf_components.crest_moving_manager.VehiclesTrackingWatcher.getVehiclesTrackingCtrl

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.crest_moving_manager.VehiclesTrackingWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_mixins.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.crest_moving_manager.VehiclesTrackingWatcher.startCurrentVehicleMechanicsTracking

- Kind: method
- Signature: (vehiclesTrackingWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.crest_moving_manager.VehiclesTrackingWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehiclesTrackingWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_wrappers.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### cgf_components.crest_moving_manager.VehiclesTrackingWatcher.startVehicleMechanicsTracking

- Kind: method
- Signature: (vehiclesTrackingWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.crest_moving_manager.VehiclesTrackingWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehiclesTrackingWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_wrappers.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### cgf_components.crest_moving_manager.VehiclesTrackingWatcher.stopCurrentVehicleMechanicsTracking

- Kind: method
- Signature: (vehiclesTrackingWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.crest_moving_manager.VehiclesTrackingWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehiclesTrackingWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_wrappers.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### cgf_components.crest_moving_manager.VehiclesTrackingWatcher.stopVehicleMechanicsTracking

- Kind: method
- Signature: (vehiclesTrackingWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.crest_moving_manager.VehiclesTrackingWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehiclesTrackingWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_wrappers.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### cgf_components.crest_moving_manager._logger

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

### cgf_components.crest_moving_manager.getVehicleEntityByVehicleGameObject

- Kind: function
- Signature: (vehicleGameObject)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleGameObject"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_common/cgf_helpers.py", 
    "first_line": 16, 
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

- cgf_components.crest_moving_manager.CREST_MOVING_STATE — DECLARES_PROPERTY → cgf_components.crest_moving_manager.CREST_MOVING_STATE.isRunning (Runtime property descriptor)
- cgf_components.crest_moving_manager.CREST_MOVING_STATE — INHERITS → enum.IntEnum (Runtime class __bases__)
- cgf_components.crest_moving_manager.CrestMovingEffectsComponent — DECLARES_METHOD → cgf_components.crest_moving_manager.CrestMovingEffectsComponent.onMechanicComponentCatching (Runtime class dictionary)
- cgf_components.crest_moving_manager.CrestMovingEffectsComponent — DECLARES_METHOD → cgf_components.crest_moving_manager.CrestMovingEffectsComponent.onMechanicComponentReleasing (Runtime class dictionary)
- cgf_components.crest_moving_manager.CrestMovingEffectsComponent — DECLARES_METHOD → cgf_components.crest_moving_manager.CrestMovingEffectsComponent.onStateTransition (Runtime class dictionary)
- cgf_components.crest_moving_manager.CrestMovingEffectsComponent — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- cgf_components.crest_moving_manager.CrestMovingEffectsComponent — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- cgf_components.crest_moving_manager.CrestMovingEffectsComponent — INHERITS → vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic (Runtime class __bases__)
- cgf_components.crest_moving_manager.CrestMovingEffectsSystem — DECLARES_METHOD → cgf_components.crest_moving_manager.CrestMovingEffectsSystem._CrestMovingEffectsSystem__onStateChanged (Runtime class dictionary)
- cgf_components.crest_moving_manager.CrestMovingEffectsSystem — DECLARES_METHOD → cgf_components.crest_moving_manager.CrestMovingEffectsSystem._CrestMovingEffectsSystem__startMoving (Runtime class dictionary)
- cgf_components.crest_moving_manager.CrestMovingEffectsSystem — DECLARES_METHOD → cgf_components.crest_moving_manager.CrestMovingEffectsSystem._CrestMovingEffectsSystem__stopActiveSound (Runtime class dictionary)
- cgf_components.crest_moving_manager.CrestMovingEffectsSystem — DECLARES_METHOD → cgf_components.crest_moving_manager.CrestMovingEffectsSystem.update (Runtime class dictionary)
- cgf_components.crest_moving_manager.CrestMovingEffectsSystem — INHERITS → CGF.System (Runtime class __bases__)
- cgf_components.crest_moving_manager.CrestMovingEffectsSystem — INHERITS → gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher (Runtime class __bases__)
- cgf_components.crest_moving_manager.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.crest_moving_manager.VehiclesTrackingWatcher — DECLARES_METHOD → cgf_components.crest_moving_manager.VehiclesTrackingWatcher.getVehiclesTrackingCtrl (Runtime class dictionary)
- cgf_components.crest_moving_manager.VehiclesTrackingWatcher — DECLARES_METHOD → cgf_components.crest_moving_manager.VehiclesTrackingWatcher.startCurrentVehicleMechanicsTracking (Runtime class dictionary)
- cgf_components.crest_moving_manager.VehiclesTrackingWatcher — DECLARES_METHOD → cgf_components.crest_moving_manager.VehiclesTrackingWatcher.startVehicleMechanicsTracking (Runtime class dictionary)
- cgf_components.crest_moving_manager.VehiclesTrackingWatcher — DECLARES_METHOD → cgf_components.crest_moving_manager.VehiclesTrackingWatcher.stopCurrentVehicleMechanicsTracking (Runtime class dictionary)
- cgf_components.crest_moving_manager.VehiclesTrackingWatcher — DECLARES_METHOD → cgf_components.crest_moving_manager.VehiclesTrackingWatcher.stopVehicleMechanicsTracking (Runtime class dictionary)
- cgf_components.crest_moving_manager.VehiclesTrackingWatcher — INHERITS → gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingWatcher (Runtime class __bases__)
- cgf_components.crest_moving_manager — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- cgf_components.crest_moving_manager — IMPORTS → CGF (Runtime module namespace reference)
- cgf_components.crest_moving_manager — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:51:31Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 24 relationships.
