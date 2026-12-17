# gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater runtime API

- Module: gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:48:26Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "VehicleMechanicStatesUpdater", 
    "VehicleMechanicUpdater", 
    "absolute_import", 
    "eventHandler", 
    "typing"
  ]
}

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater.VehicleMechanicStatesUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "onMechanicComponentCatching", 
    "onMechanicComponentReleasing"
  ], 
  "bases": [
    "gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater"
  ]
}

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater.VehicleMechanicStatesUpdater.onMechanicComponentCatching

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater.VehicleMechanicStatesUpdater", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/mechanics/mechanic_states_updater.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater.VehicleMechanicStatesUpdater.onMechanicComponentReleasing

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater.VehicleMechanicStatesUpdater", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/mechanics/mechanic_states_updater.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater.VehicleMechanicUpdater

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

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater.VehicleMechanicUpdater.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater.VehicleMechanicUpdater", 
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

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater.VehicleMechanicUpdater.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater.VehicleMechanicUpdater", 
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

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater.eventHandler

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

- gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater.VehicleMechanicStatesUpdater — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater.VehicleMechanicStatesUpdater.onMechanicComponentCatching (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater.VehicleMechanicStatesUpdater — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater.VehicleMechanicStatesUpdater.onMechanicComponentReleasing (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater.VehicleMechanicStatesUpdater — INHERITS → gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater.VehicleMechanicUpdater — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater.VehicleMechanicUpdater.finalize (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater.VehicleMechanicUpdater — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater.VehicleMechanicUpdater.initialize (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater.VehicleMechanicUpdater — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater.VehicleMechanicUpdater — INHERITS → gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater.VehicleMechanicUpdater — INHERITS → gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater.VehicleMechanicUpdater — INHERITS → vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_states_updater — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:48:26Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 10 relationships.
