# vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events runtime API

- Module: vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:41Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "AuxiliaryRocketLauncherStatesCoreIntegration", 
    "AuxiliaryRocketLauncherStatesEvents", 
    "IMechanicStatesListenerLogic", 
    "MechanicStatesEvents", 
    "VehicleComponentEventsCoreIntegration", 
    "absolute_import", 
    "eventHandler", 
    "gun_events", 
    "last_cached_method", 
    "typing"
  ]
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.AuxiliaryRocketLauncherStatesCoreIntegration

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_AuxiliaryRocketLauncherStatesCoreIntegration__postReloadEvent", 
    "onStateObservation", 
    "onStatePrepared"
  ], 
  "bases": [
    "vehicles.components.component_events.VehicleComponentEventsCoreIntegration", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.AuxiliaryRocketLauncherStatesCoreIntegration._AuxiliaryRocketLauncherStatesCoreIntegration__postReloadEvent

- Kind: method
- Signature: (this, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.AuxiliaryRocketLauncherStatesCoreIntegration"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.AuxiliaryRocketLauncherStatesCoreIntegration.onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.AuxiliaryRocketLauncherStatesCoreIntegration"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.AuxiliaryRocketLauncherStatesCoreIntegration.onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.AuxiliaryRocketLauncherStatesCoreIntegration"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.AuxiliaryRocketLauncherStatesEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_createCoreIntegration"
  ], 
  "bases": [
    "vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents"
  ]
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.AuxiliaryRocketLauncherStatesEvents._createCoreIntegration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.AuxiliaryRocketLauncherStatesEvents"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.IMechanicStatesListenerLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "onStateObservation", 
    "onStatePrepared", 
    "onStateTick", 
    "onStateTransition"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.IMechanicStatesListenerLogic.onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.IMechanicStatesListenerLogic"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.IMechanicStatesListenerLogic.onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.IMechanicStatesListenerLogic"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.IMechanicStatesListenerLogic.onStateTick

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.IMechanicStatesListenerLogic"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.IMechanicStatesListenerLogic.onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.IMechanicStatesListenerLogic"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.MechanicStatesEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_MechanicStatesEvents__lateStateObservation", 
    "_MechanicStatesEvents__lateStatePrepared", 
    "_MechanicStatesEvents__tickState", 
    "_createEventsDebugger", 
    "_getComponent", 
    "_isStateTransition", 
    "destroy", 
    "lateSubscribe", 
    "processStatePrepared", 
    "updateMechanicState"
  ], 
  "bases": [
    "events_containers.common.containers.events.ClientEventsContainer", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic"
  ]
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.MechanicStatesEvents._MechanicStatesEvents__lateStateObservation

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.MechanicStatesEvents"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.MechanicStatesEvents._MechanicStatesEvents__lateStatePrepared

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.MechanicStatesEvents"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.MechanicStatesEvents._MechanicStatesEvents__tickState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.MechanicStatesEvents"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.MechanicStatesEvents._createEventsDebugger

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.MechanicStatesEvents"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.MechanicStatesEvents._getComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.MechanicStatesEvents"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.MechanicStatesEvents._isStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.MechanicStatesEvents"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.MechanicStatesEvents.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.MechanicStatesEvents"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.MechanicStatesEvents.lateSubscribe

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.MechanicStatesEvents"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.MechanicStatesEvents.processStatePrepared

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.MechanicStatesEvents"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.MechanicStatesEvents.updateMechanicState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.MechanicStatesEvents"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.VehicleComponentEventsCoreIntegration

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_attachToEventsContainer"
  ], 
  "bases": [
    "events_containers.common.containers.events.ClientEventsContainerCoreIntegration"
  ]
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.VehicleComponentEventsCoreIntegration._attachToEventsContainer

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.VehicleComponentEventsCoreIntegration"
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.eventHandler

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.last_cached_method

- Kind: function
- Signature: (key=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.AuxiliaryRocketLauncherStatesCoreIntegration — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.AuxiliaryRocketLauncherStatesCoreIntegration._AuxiliaryRocketLauncherStatesCoreIntegration__postReloadEvent (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.AuxiliaryRocketLauncherStatesCoreIntegration — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.AuxiliaryRocketLauncherStatesCoreIntegration.onStateObservation (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.AuxiliaryRocketLauncherStatesCoreIntegration — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.AuxiliaryRocketLauncherStatesCoreIntegration.onStatePrepared (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.AuxiliaryRocketLauncherStatesCoreIntegration — INHERITS → vehicles.components.component_events.VehicleComponentEventsCoreIntegration (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.AuxiliaryRocketLauncherStatesCoreIntegration — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.AuxiliaryRocketLauncherStatesEvents — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.AuxiliaryRocketLauncherStatesEvents._createCoreIntegration (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.AuxiliaryRocketLauncherStatesEvents — INHERITS → vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.IMechanicStatesListenerLogic — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.IMechanicStatesListenerLogic.onStateObservation (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.IMechanicStatesListenerLogic — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.IMechanicStatesListenerLogic.onStatePrepared (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.IMechanicStatesListenerLogic — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.IMechanicStatesListenerLogic.onStateTick (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.IMechanicStatesListenerLogic — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.IMechanicStatesListenerLogic.onStateTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.IMechanicStatesListenerLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.MechanicStatesEvents._MechanicStatesEvents__lateStateObservation (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.MechanicStatesEvents._MechanicStatesEvents__lateStatePrepared (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.MechanicStatesEvents._MechanicStatesEvents__tickState (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.MechanicStatesEvents._createEventsDebugger (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.MechanicStatesEvents._getComponent (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.MechanicStatesEvents._isStateTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.MechanicStatesEvents.destroy (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.MechanicStatesEvents.lateSubscribe (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.MechanicStatesEvents.processStatePrepared (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.MechanicStatesEvents.updateMechanicState (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.MechanicStatesEvents — INHERITS → events_containers.common.containers.events.ClientEventsContainer (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.MechanicStatesEvents — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.VehicleComponentEventsCoreIntegration — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.VehicleComponentEventsCoreIntegration._attachToEventsContainer (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events.VehicleComponentEventsCoreIntegration — INHERITS → events_containers.common.containers.events.ClientEventsContainerCoreIntegration (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events — IMPORTS → cgf_events.gun_events (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.auxiliary_rocket_launcher.mechanic_events — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:41Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 28 relationships.
