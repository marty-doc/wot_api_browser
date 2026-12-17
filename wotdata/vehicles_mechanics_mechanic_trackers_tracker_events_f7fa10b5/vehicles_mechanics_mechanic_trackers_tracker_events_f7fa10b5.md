# vehicles.mechanics.mechanic_trackers.tracker_events runtime API

- Module: vehicles.mechanics.mechanic_trackers.tracker_events
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:51Z
- Symbols: 56
- Resources: 0

## Runtime symbols

### vehicles.mechanics.mechanic_trackers.tracker_events

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ClientEventsContainer", 
    "ContainersListener", 
    "IComponentLifeCycleListenerLogic", 
    "IVehicleEventsListenerLogic", 
    "IVehicleMechanicsTrackerLogic", 
    "TRACKABLE_VEHICLE_MECHANICS", 
    "VehicleMechanicsTracker", 
    "_TrackableComponentCriteria", 
    "absolute_import", 
    "eventHandler", 
    "getVehicleMechanicsComponents", 
    "isLifeCycleComponent", 
    "isValidMechanicComponent", 
    "typing", 
    "viewitems", 
    "viewvalues", 
    "weakref"
  ]
}

### vehicles.mechanics.mechanic_trackers.tracker_events.ClientEventsContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_createCoreIntegration", 
    "_createEventsDebugger", 
    "_createLateEvent", 
    "_createTimeIntervalEvent", 
    "hasListeners"
  ], 
  "bases": [
    "events_container.EventsContainer", 
    "events_containers.common.containers.interfaces.IClientEventsContainer"
  ]
}

### vehicles.mechanics.mechanic_trackers.tracker_events.ClientEventsContainer._createCoreIntegration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.ClientEventsContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/containers/events.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.tracker_events.ClientEventsContainer._createEventsDebugger

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.ClientEventsContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/containers/events.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.tracker_events.ClientEventsContainer._createLateEvent

- Kind: method
- Signature: (self, lateCallback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.ClientEventsContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lateCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/containers/events.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.tracker_events.ClientEventsContainer._createTimeIntervalEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.ClientEventsContainer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "interval", 
      "timeCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/events_containers/common/containers/events.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.tracker_events.ClientEventsContainer.hasListeners

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.ClientEventsContainer"
}

### vehicles.mechanics.mechanic_trackers.tracker_events.ContainersListener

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

### vehicles.mechanics.mechanic_trackers.tracker_events.ContainersListener.lateSubscribeTo

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.ContainersListener", 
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

### vehicles.mechanics.mechanic_trackers.tracker_events.ContainersListener.subscribeTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.ContainersListener", 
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

### vehicles.mechanics.mechanic_trackers.tracker_events.IComponentLifeCycleListenerLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "onComponentAppearanceReady", 
    "onComponentAppearanceReset", 
    "onComponentAvatarReady", 
    "onComponentDestroyed", 
    "onComponentParamsCollected"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.mechanic_trackers.tracker_events.IComponentLifeCycleListenerLogic.onComponentAppearanceReady

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.IComponentLifeCycleListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/components/life_cycle/interfaces.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.tracker_events.IComponentLifeCycleListenerLogic.onComponentAppearanceReset

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.IComponentLifeCycleListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/components/life_cycle/interfaces.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.tracker_events.IComponentLifeCycleListenerLogic.onComponentAvatarReady

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.IComponentLifeCycleListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/components/life_cycle/interfaces.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.tracker_events.IComponentLifeCycleListenerLogic.onComponentDestroyed

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.IComponentLifeCycleListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/components/life_cycle/interfaces.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.tracker_events.IComponentLifeCycleListenerLogic.onComponentParamsCollected

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.IComponentLifeCycleListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/components/life_cycle/interfaces.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "onAppearanceReady", 
    "onAppearanceReset", 
    "onCollectAmmoStates", 
    "onCollectShotParams", 
    "onCurrentShellChanged", 
    "onDiscreteShotDone", 
    "onDynamicComponentCreated", 
    "onDynamicComponentDestroyed", 
    "onObserverVehicleDataUpdated", 
    "onShowDamageFromShot", 
    "onSiegeStateUpdated", 
    "onVehicleDestroyed", 
    "onVehicleHealthChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/entities/vehicle_events/interfaces.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onAppearanceReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/entities/vehicle_events/interfaces.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onCollectAmmoStates

- Kind: method
- Signature: (self, ammoStates)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ammoStates"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/entities/vehicle_events/interfaces.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onCollectShotParams

- Kind: method
- Signature: (self, shotParamsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shotParamsList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/entities/vehicle_events/interfaces.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onCurrentShellChanged

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/entities/vehicle_events/interfaces.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onDiscreteShotDone

- Kind: method
- Signature: (self, gunInstallationSlot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gunInstallationSlot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/entities/vehicle_events/interfaces.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onDynamicComponentCreated

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/entities/vehicle_events/interfaces.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onDynamicComponentDestroyed

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/entities/vehicle_events/interfaces.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onObserverVehicleDataUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/entities/vehicle_events/interfaces.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onShowDamageFromShot

- Kind: method
- Signature: (self, attackerID, hitPoints, effectsIndex, damageFactor, lastMaterialIsShield)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "attackerID", 
      "hitPoints", 
      "effectsIndex", 
      "damageFactor", 
      "lastMaterialIsShield"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/entities/vehicle_events/interfaces.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onSiegeStateUpdated

- Kind: method
- Signature: (self, newState, timeToNextMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "newState", 
      "timeToNextMode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/entities/vehicle_events/interfaces.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onVehicleDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/entities/vehicle_events/interfaces.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onVehicleHealthChanged

- Kind: method
- Signature: (self, vehicleID, newHealth, oldHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "newHealth", 
      "oldHealth"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/entities/vehicle_events/interfaces.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleMechanicsTrackerLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getTrackedComponent", 
    "onMechanicComponentCatching", 
    "onMechanicComponentReleasing", 
    "onMechanicComponentsUpdate", 
    "trackedComponents"
  ], 
  "bases": [
    "vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerListenerLogic"
  ]
}

### vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleMechanicsTrackerLogic.getTrackedComponent

- Kind: method
- Signature: (self, mechanic)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleMechanicsTrackerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mechanic"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_trackers/tracker_interfaces.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleMechanicsTrackerLogic.trackedComponents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleMechanicsTrackerLogic"
}

### vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_VehicleMechanicsTracker__catchMechanicComponent", 
    "_VehicleMechanicsTracker__catchMechanicComponents", 
    "_VehicleMechanicsTracker__lateMechanicComponentHandler", 
    "_VehicleMechanicsTracker__lateMechanicComponentsUpdate", 
    "_VehicleMechanicsTracker__releaseMechanicComponent", 
    "_VehicleMechanicsTracker__releaseMechanicComponents", 
    "destroy", 
    "getTrackedComponent", 
    "lateSubscribe", 
    "onComponentDestroyed", 
    "onDynamicComponentCreated", 
    "onVehicleEntityCatching", 
    "onVehicleEntityReleasing", 
    "trackedComponents", 
    "unsubscribe"
  ], 
  "bases": [
    "events_containers.common.containers.events.ClientEventsContainer", 
    "events_containers.common.containers.listener.ContainersListener", 
    "vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerLogic", 
    "vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic", 
    "events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic"
  ]
}

### vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker._VehicleMechanicsTracker__catchMechanicComponent

- Kind: method
- Signature: (self, mechanicComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mechanicComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_trackers/tracker_events.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker._VehicleMechanicsTracker__catchMechanicComponents

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_trackers/tracker_events.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker._VehicleMechanicsTracker__lateMechanicComponentHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_trackers/tracker_events.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker._VehicleMechanicsTracker__lateMechanicComponentsUpdate

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_trackers/tracker_events.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker._VehicleMechanicsTracker__releaseMechanicComponent

- Kind: method
- Signature: (self, mechanicComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mechanicComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_trackers/tracker_events.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker._VehicleMechanicsTracker__releaseMechanicComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_trackers/tracker_events.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_trackers/tracker_events.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker.getTrackedComponent

- Kind: method
- Signature: (self, mechanic)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mechanic"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_trackers/tracker_events.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker.lateSubscribe

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_trackers/tracker_events.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker.onComponentDestroyed

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_trackers/tracker_events.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker.onDynamicComponentCreated

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_trackers/tracker_events.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker.onVehicleEntityCatching

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_trackers/tracker_events.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker.onVehicleEntityReleasing

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_trackers/tracker_events.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker.trackedComponents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker"
}

### vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker.unsubscribe

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_trackers/tracker_events.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.tracker_events._TrackableComponentCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.mechanic_trackers.tracker_events.eventHandler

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

### vehicles.mechanics.mechanic_trackers.tracker_events.getVehicleMechanicsComponents

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_helpers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.tracker_events.isLifeCycleComponent

- Kind: function
- Signature: (component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/components/life_cycle/__init__.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.tracker_events.isValidMechanicComponent

- Kind: function
- Signature: (component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_helpers.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.tracker_events.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### vehicles.mechanics.mechanic_trackers.tracker_events.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicles.mechanics.mechanic_trackers.tracker_events.ClientEventsContainer — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.tracker_events.ClientEventsContainer._createCoreIntegration (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.ClientEventsContainer — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.tracker_events.ClientEventsContainer._createEventsDebugger (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.ClientEventsContainer — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.tracker_events.ClientEventsContainer._createLateEvent (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.ClientEventsContainer — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.tracker_events.ClientEventsContainer._createTimeIntervalEvent (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.ClientEventsContainer — DECLARES_PROPERTY → vehicles.mechanics.mechanic_trackers.tracker_events.ClientEventsContainer.hasListeners (Runtime property descriptor)
- vehicles.mechanics.mechanic_trackers.tracker_events.ClientEventsContainer — INHERITS → events_container.EventsContainer (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.tracker_events.ClientEventsContainer — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.tracker_events.ContainersListener — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.tracker_events.ContainersListener.lateSubscribeTo (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.ContainersListener — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.tracker_events.ContainersListener.subscribeTo (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.ContainersListener — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.tracker_events.ContainersListener — INHERITS → events_handler.EventsHandler (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.tracker_events.IComponentLifeCycleListenerLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.tracker_events.IComponentLifeCycleListenerLogic.onComponentAppearanceReady (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.IComponentLifeCycleListenerLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.tracker_events.IComponentLifeCycleListenerLogic.onComponentAppearanceReset (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.IComponentLifeCycleListenerLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.tracker_events.IComponentLifeCycleListenerLogic.onComponentAvatarReady (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.IComponentLifeCycleListenerLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.tracker_events.IComponentLifeCycleListenerLogic.onComponentDestroyed (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.IComponentLifeCycleListenerLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.tracker_events.IComponentLifeCycleListenerLogic.onComponentParamsCollected (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.IComponentLifeCycleListenerLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onAppearanceReady (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onAppearanceReset (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onCollectAmmoStates (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onCollectShotParams (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onCurrentShellChanged (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onDiscreteShotDone (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onDynamicComponentCreated (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onDynamicComponentDestroyed (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onObserverVehicleDataUpdated (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onShowDamageFromShot (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onSiegeStateUpdated (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onVehicleDestroyed (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic.onVehicleHealthChanged (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleEventsListenerLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleMechanicsTrackerLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleMechanicsTrackerLogic.getTrackedComponent (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleMechanicsTrackerLogic — DECLARES_PROPERTY → vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleMechanicsTrackerLogic.trackedComponents (Runtime property descriptor)
- vehicles.mechanics.mechanic_trackers.tracker_events.IVehicleMechanicsTrackerLogic — INHERITS → vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerListenerLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker._VehicleMechanicsTracker__catchMechanicComponent (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker._VehicleMechanicsTracker__catchMechanicComponents (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker._VehicleMechanicsTracker__lateMechanicComponentHandler (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker._VehicleMechanicsTracker__lateMechanicComponentsUpdate (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker._VehicleMechanicsTracker__releaseMechanicComponent (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker._VehicleMechanicsTracker__releaseMechanicComponents (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker.destroy (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker.getTrackedComponent (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker.lateSubscribe (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker.onComponentDestroyed (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker.onDynamicComponentCreated (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker.onVehicleEntityCatching (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker.onVehicleEntityReleasing (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker.unsubscribe (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker — DECLARES_PROPERTY → vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker.trackedComponents (Runtime property descriptor)
- vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker — INHERITS → events_containers.common.containers.events.ClientEventsContainer (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker — INHERITS → events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker — INHERITS → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.tracker_events.VehicleMechanicsTracker — INHERITS → vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.tracker_events._TrackableComponentCriteria — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.tracker_events — IMPORTS → typing (Runtime module namespace reference)
- vehicles.mechanics.mechanic_trackers.tracker_events — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:51Z | runtime_introspection | Read-only REPL inventory: 56 symbols and 57 relationships.
