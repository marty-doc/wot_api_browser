# vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events runtime API

- Module: vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:38Z
- Symbols: 42
- Resources: 0

## Runtime symbols

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BustleFeedStatesEvents", 
    "BustleFeedVfxCoreIntegration", 
    "CallbackDelayer", 
    "IBustleFeedEventsLogic", 
    "IBustleFeedListenerLogic", 
    "IMechanicStatesListenerLogic", 
    "MechanicStatesEvents", 
    "VehicleComponentEventsCoreIntegration", 
    "_INIT_VAR_VAL", 
    "_logger", 
    "absolute_import", 
    "eventHandler", 
    "logging", 
    "updateVariable"
  ]
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.BustleFeedStatesEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_createCoreIntegration", 
    "processReloadTriggered"
  ], 
  "bases": [
    "vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents", 
    "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_interfaces.IBustleFeedEventsLogic"
  ]
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.BustleFeedStatesEvents._createCoreIntegration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.BustleFeedStatesEvents"
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.BustleFeedStatesEvents.processReloadTriggered

- Kind: method
- Signature: (self, shell, side, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.BustleFeedStatesEvents"
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.BustleFeedVfxCoreIntegration

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_BustleFeedVfxCoreIntegration__updateVariables", 
    "_BustleFeedVfxCoreIntegration__updateVariablesDelayed", 
    "onEventsContainerDestroy", 
    "onReloadTriggered"
  ], 
  "bases": [
    "vehicles.components.component_events.VehicleComponentEventsCoreIntegration", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic", 
    "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_interfaces.IBustleFeedListenerLogic"
  ]
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.BustleFeedVfxCoreIntegration._BustleFeedVfxCoreIntegration__updateVariables

- Kind: method
- Signature: (self, shell, side)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.BustleFeedVfxCoreIntegration"
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.BustleFeedVfxCoreIntegration._BustleFeedVfxCoreIntegration__updateVariablesDelayed

- Kind: method
- Signature: (self, shell, side)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.BustleFeedVfxCoreIntegration"
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.BustleFeedVfxCoreIntegration.onEventsContainerDestroy

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.BustleFeedVfxCoreIntegration"
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.BustleFeedVfxCoreIntegration.onReloadTriggered

- Kind: method
- Signature: (self, shell, side, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.BustleFeedVfxCoreIntegration"
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.CallbackDelayer"
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.CallbackDelayer"
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.CallbackDelayer"
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.CallbackDelayer"
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.CallbackDelayer"
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.CallbackDelayer"
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.IBustleFeedEventsLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "onReloadTriggered", 
    "processReloadTriggered"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.IBustleFeedEventsLogic.processReloadTriggered

- Kind: method
- Signature: (self, shell, side, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.IBustleFeedEventsLogic"
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.IBustleFeedListenerLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "onReloadTriggered"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.IBustleFeedListenerLogic.onReloadTriggered

- Kind: method
- Signature: (self, shell, side, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.IBustleFeedListenerLogic"
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.IMechanicStatesListenerLogic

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

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.IMechanicStatesListenerLogic.onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.IMechanicStatesListenerLogic"
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.IMechanicStatesListenerLogic.onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.IMechanicStatesListenerLogic"
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.IMechanicStatesListenerLogic.onStateTick

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.IMechanicStatesListenerLogic"
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.IMechanicStatesListenerLogic.onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.IMechanicStatesListenerLogic"
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.MechanicStatesEvents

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

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.MechanicStatesEvents._MechanicStatesEvents__lateStateObservation

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.MechanicStatesEvents"
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.MechanicStatesEvents._MechanicStatesEvents__lateStatePrepared

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.MechanicStatesEvents"
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.MechanicStatesEvents._MechanicStatesEvents__tickState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.MechanicStatesEvents"
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.MechanicStatesEvents._createEventsDebugger

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.MechanicStatesEvents"
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.MechanicStatesEvents._getComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.MechanicStatesEvents"
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.MechanicStatesEvents._isStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.MechanicStatesEvents"
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.MechanicStatesEvents.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.MechanicStatesEvents"
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.MechanicStatesEvents.lateSubscribe

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.MechanicStatesEvents"
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.MechanicStatesEvents.processStatePrepared

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.MechanicStatesEvents"
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.MechanicStatesEvents.updateMechanicState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.MechanicStatesEvents"
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.VehicleComponentEventsCoreIntegration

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

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.VehicleComponentEventsCoreIntegration._attachToEventsContainer

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.VehicleComponentEventsCoreIntegration"
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events._INIT_VAR_VAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events._logger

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

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.eventHandler

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.updateVariable

- Kind: function
- Signature: (go, varName, value)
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

- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.BustleFeedStatesEvents — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.BustleFeedStatesEvents._createCoreIntegration (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.BustleFeedStatesEvents — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.BustleFeedStatesEvents.processReloadTriggered (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.BustleFeedStatesEvents — INHERITS → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_interfaces.IBustleFeedEventsLogic (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.BustleFeedStatesEvents — INHERITS → vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.BustleFeedVfxCoreIntegration — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.BustleFeedVfxCoreIntegration._BustleFeedVfxCoreIntegration__updateVariables (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.BustleFeedVfxCoreIntegration — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.BustleFeedVfxCoreIntegration._BustleFeedVfxCoreIntegration__updateVariablesDelayed (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.BustleFeedVfxCoreIntegration — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.BustleFeedVfxCoreIntegration.onEventsContainerDestroy (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.BustleFeedVfxCoreIntegration — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.BustleFeedVfxCoreIntegration.onReloadTriggered (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.BustleFeedVfxCoreIntegration — INHERITS → vehicles.components.component_events.VehicleComponentEventsCoreIntegration (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.BustleFeedVfxCoreIntegration — INHERITS → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_interfaces.IBustleFeedListenerLogic (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.BustleFeedVfxCoreIntegration — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.CallbackDelayer — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.CallbackDelayer — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.CallbackDelayer — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.CallbackDelayer.delayCallback (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.CallbackDelayer — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.CallbackDelayer.destroy (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.CallbackDelayer — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.CallbackDelayer — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.CallbackDelayer.stopCallback (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.IBustleFeedEventsLogic — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.IBustleFeedEventsLogic.processReloadTriggered (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.IBustleFeedEventsLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.IBustleFeedListenerLogic — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.IBustleFeedListenerLogic.onReloadTriggered (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.IBustleFeedListenerLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.IMechanicStatesListenerLogic — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.IMechanicStatesListenerLogic.onStateObservation (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.IMechanicStatesListenerLogic — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.IMechanicStatesListenerLogic.onStatePrepared (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.IMechanicStatesListenerLogic — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.IMechanicStatesListenerLogic.onStateTick (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.IMechanicStatesListenerLogic — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.IMechanicStatesListenerLogic.onStateTransition (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.IMechanicStatesListenerLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.MechanicStatesEvents._MechanicStatesEvents__lateStateObservation (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.MechanicStatesEvents._MechanicStatesEvents__lateStatePrepared (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.MechanicStatesEvents._MechanicStatesEvents__tickState (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.MechanicStatesEvents._createEventsDebugger (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.MechanicStatesEvents._getComponent (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.MechanicStatesEvents._isStateTransition (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.MechanicStatesEvents.destroy (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.MechanicStatesEvents.lateSubscribe (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.MechanicStatesEvents.processStatePrepared (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.MechanicStatesEvents.updateMechanicState (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.MechanicStatesEvents — INHERITS → events_containers.common.containers.events.ClientEventsContainer (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.MechanicStatesEvents — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.VehicleComponentEventsCoreIntegration — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.VehicleComponentEventsCoreIntegration._attachToEventsContainer (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events.VehicleComponentEventsCoreIntegration — INHERITS → events_containers.common.containers.events.ClientEventsContainerCoreIntegration (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- vehicles.mechanics.generic_mechanics.bustle_feed.mechanic_events — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:38Z | runtime_introspection | Read-only REPL inventory: 42 symbols and 43 relationships.
