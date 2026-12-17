# gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater runtime API

- Module: gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:48:24Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DualAccuracyUpdater", 
    "IDualAccuracyView", 
    "VehicleMechanicKeys", 
    "VehicleMechanicUpdater", 
    "absolute_import", 
    "eventHandler", 
    "typing"
  ]
}

### gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.DualAccuracyUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_DualAccuracyUpdater__onSetDualAccState", 
    "destroy", 
    "onMechanicComponentCatching", 
    "onMechanicComponentReleasing"
  ], 
  "bases": [
    "gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater"
  ]
}

### gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.DualAccuracyUpdater._DualAccuracyUpdater__onSetDualAccState

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.DualAccuracyUpdater", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/mechanics/dual_accuracy_updater.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.DualAccuracyUpdater.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.DualAccuracyUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/mechanics/dual_accuracy_updater.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.DualAccuracyUpdater.onMechanicComponentCatching

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.DualAccuracyUpdater", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/mechanics/dual_accuracy_updater.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.DualAccuracyUpdater.onMechanicComponentReleasing

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.DualAccuracyUpdater", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/mechanics/dual_accuracy_updater.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.IDualAccuracyView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "setDualAccuracyState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.IDualAccuracyView.setDualAccuracyState

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.IDualAccuracyView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/mechanics/dual_accuracy_updater.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.VehicleMechanicKeys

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

### gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.VehicleMechanicUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "finalize", 
    "initialize"
  ], 
  "bases": [
    "gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater", 
    "events_containers.common.containers.listener.ContainersListener", 
    "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher", 
    "vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic"
  ]
}

### gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.VehicleMechanicUpdater.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.VehicleMechanicUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/mechanics/mechanics_common.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.VehicleMechanicUpdater.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.VehicleMechanicUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/mechanics/mechanics_common.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.eventHandler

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.DualAccuracyUpdater — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.DualAccuracyUpdater._DualAccuracyUpdater__onSetDualAccState (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.DualAccuracyUpdater — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.DualAccuracyUpdater.destroy (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.DualAccuracyUpdater — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.DualAccuracyUpdater.onMechanicComponentCatching (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.DualAccuracyUpdater — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.DualAccuracyUpdater.onMechanicComponentReleasing (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.DualAccuracyUpdater — INHERITS → gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.IDualAccuracyView — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.IDualAccuracyView.setDualAccuracyState (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.IDualAccuracyView — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.VehicleMechanicUpdater — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.VehicleMechanicUpdater.finalize (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.VehicleMechanicUpdater — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.VehicleMechanicUpdater.initialize (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.VehicleMechanicUpdater — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.VehicleMechanicUpdater — INHERITS → gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.VehicleMechanicUpdater — INHERITS → gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater.VehicleMechanicUpdater — INHERITS → vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.dual_accuracy_updater — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:48:24Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 15 relationships.
