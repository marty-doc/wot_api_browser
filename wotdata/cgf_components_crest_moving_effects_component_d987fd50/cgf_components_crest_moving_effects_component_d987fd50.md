# cgf_components.crest_moving_effects_component runtime API

- Module: cgf_components.crest_moving_effects_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:12Z
- Symbols: 34
- Resources: 0

## Runtime symbols

### cgf_components.crest_moving_effects_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "ContainersListener", 
    "CrestMovingEffectsComponent", 
    "Event", 
    "IMechanicStatesListenerLogic", 
    "IVehicleMechanicsTrackerListenerLogic", 
    "Sound3DComponent", 
    "TYPE_CHECKING", 
    "_logger", 
    "absolute_import", 
    "eventHandler", 
    "logging", 
    "registerComponent"
  ]
}

### cgf_components.crest_moving_effects_component.ComponentProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.crest_moving_effects_component.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.crest_moving_effects_component.ComponentProperty"
}

### cgf_components.crest_moving_effects_component.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.crest_moving_effects_component.ComponentProperty"
}

### cgf_components.crest_moving_effects_component.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.crest_moving_effects_component.ComponentProperty"
}

### cgf_components.crest_moving_effects_component.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.crest_moving_effects_component.ComponentProperty"
}

### cgf_components.crest_moving_effects_component.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components.crest_moving_effects_component.ComponentProperty"
}

### cgf_components.crest_moving_effects_component.ContainersListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "lateSubscribeTo", 
    "subscribeTo"
  ], 
  "bases": [
    "events_handler.EventsHandler", 
    "events_containers.common.containers.interfaces.IClientEventsContainerListener"
  ]
}

### cgf_components.crest_moving_effects_component.ContainersListener.lateSubscribeTo

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.crest_moving_effects_component.ContainersListener"
}

### cgf_components.crest_moving_effects_component.ContainersListener.subscribeTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.crest_moving_effects_component.ContainersListener"
}

### cgf_components.crest_moving_effects_component.CrestMovingEffectsComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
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

### cgf_components.crest_moving_effects_component.CrestMovingEffectsComponent.onMechanicComponentCatching

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.crest_moving_effects_component.CrestMovingEffectsComponent"
}

### cgf_components.crest_moving_effects_component.CrestMovingEffectsComponent.onMechanicComponentReleasing

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.crest_moving_effects_component.CrestMovingEffectsComponent"
}

### cgf_components.crest_moving_effects_component.CrestMovingEffectsComponent.onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.crest_moving_effects_component.CrestMovingEffectsComponent"
}

### cgf_components.crest_moving_effects_component.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### cgf_components.crest_moving_effects_component.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.crest_moving_effects_component.Event"
}

### cgf_components.crest_moving_effects_component.IMechanicStatesListenerLogic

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

### cgf_components.crest_moving_effects_component.IMechanicStatesListenerLogic.onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.crest_moving_effects_component.IMechanicStatesListenerLogic"
}

### cgf_components.crest_moving_effects_component.IMechanicStatesListenerLogic.onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.crest_moving_effects_component.IMechanicStatesListenerLogic"
}

### cgf_components.crest_moving_effects_component.IMechanicStatesListenerLogic.onStateTick

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.crest_moving_effects_component.IMechanicStatesListenerLogic"
}

### cgf_components.crest_moving_effects_component.IMechanicStatesListenerLogic.onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.crest_moving_effects_component.IMechanicStatesListenerLogic"
}

### cgf_components.crest_moving_effects_component.IVehicleMechanicsTrackerListenerLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "onMechanicComponentCatching", 
    "onMechanicComponentReleasing", 
    "onMechanicComponentsUpdate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components.crest_moving_effects_component.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentCatching

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.crest_moving_effects_component.IVehicleMechanicsTrackerListenerLogic"
}

### cgf_components.crest_moving_effects_component.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentReleasing

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.crest_moving_effects_component.IVehicleMechanicsTrackerListenerLogic"
}

### cgf_components.crest_moving_effects_component.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentsUpdate

- Kind: method
- Signature: (self, components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.crest_moving_effects_component.IVehicleMechanicsTrackerListenerLogic"
}

### cgf_components.crest_moving_effects_component.Sound3DComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "isPlaying", 
    "objectName", 
    "play", 
    "stop"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### cgf_components.crest_moving_effects_component.Sound3DComponent.isPlaying

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isPlaying(self: Sound.Sound3DComponent) -> bool


Attributes JSON:
{
  "owner_class": "cgf_components.crest_moving_effects_component.Sound3DComponent"
}

### cgf_components.crest_moving_effects_component.Sound3DComponent.objectName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components.crest_moving_effects_component.Sound3DComponent"
}

### cgf_components.crest_moving_effects_component.Sound3DComponent.play

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

play(self: Sound.Sound3DComponent) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.crest_moving_effects_component.Sound3DComponent"
}

### cgf_components.crest_moving_effects_component.Sound3DComponent.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

stop(self: Sound.Sound3DComponent) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.crest_moving_effects_component.Sound3DComponent"
}

### cgf_components.crest_moving_effects_component.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### cgf_components.crest_moving_effects_component._logger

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

### cgf_components.crest_moving_effects_component.eventHandler

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### cgf_components.crest_moving_effects_component.registerComponent

- Kind: function
- Signature: (cls)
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

- cgf_components.crest_moving_effects_component.ComponentProperty — DECLARES_METHOD → cgf_components.crest_moving_effects_component.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components.crest_moving_effects_component.ComponentProperty — DECLARES_PROPERTY → cgf_components.crest_moving_effects_component.ComponentProperty.index (Runtime property descriptor)
- cgf_components.crest_moving_effects_component.ComponentProperty — DECLARES_PROPERTY → cgf_components.crest_moving_effects_component.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components.crest_moving_effects_component.ComponentProperty — DECLARES_PROPERTY → cgf_components.crest_moving_effects_component.ComponentProperty.name (Runtime property descriptor)
- cgf_components.crest_moving_effects_component.ComponentProperty — DECLARES_PROPERTY → cgf_components.crest_moving_effects_component.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components.crest_moving_effects_component.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.crest_moving_effects_component.ContainersListener — DECLARES_METHOD → cgf_components.crest_moving_effects_component.ContainersListener.lateSubscribeTo (Runtime class dictionary)
- cgf_components.crest_moving_effects_component.ContainersListener — DECLARES_METHOD → cgf_components.crest_moving_effects_component.ContainersListener.subscribeTo (Runtime class dictionary)
- cgf_components.crest_moving_effects_component.ContainersListener — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- cgf_components.crest_moving_effects_component.ContainersListener — INHERITS → events_handler.EventsHandler (Runtime class __bases__)
- cgf_components.crest_moving_effects_component.CrestMovingEffectsComponent — DECLARES_METHOD → cgf_components.crest_moving_effects_component.CrestMovingEffectsComponent.onMechanicComponentCatching (Runtime class dictionary)
- cgf_components.crest_moving_effects_component.CrestMovingEffectsComponent — DECLARES_METHOD → cgf_components.crest_moving_effects_component.CrestMovingEffectsComponent.onMechanicComponentReleasing (Runtime class dictionary)
- cgf_components.crest_moving_effects_component.CrestMovingEffectsComponent — DECLARES_METHOD → cgf_components.crest_moving_effects_component.CrestMovingEffectsComponent.onStateTransition (Runtime class dictionary)
- cgf_components.crest_moving_effects_component.CrestMovingEffectsComponent — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- cgf_components.crest_moving_effects_component.CrestMovingEffectsComponent — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- cgf_components.crest_moving_effects_component.CrestMovingEffectsComponent — INHERITS → vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic (Runtime class __bases__)
- cgf_components.crest_moving_effects_component.Event — DECLARES_METHOD → cgf_components.crest_moving_effects_component.Event.clear (Runtime class dictionary)
- cgf_components.crest_moving_effects_component.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- cgf_components.crest_moving_effects_component.IMechanicStatesListenerLogic — DECLARES_METHOD → cgf_components.crest_moving_effects_component.IMechanicStatesListenerLogic.onStateObservation (Runtime class dictionary)
- cgf_components.crest_moving_effects_component.IMechanicStatesListenerLogic — DECLARES_METHOD → cgf_components.crest_moving_effects_component.IMechanicStatesListenerLogic.onStatePrepared (Runtime class dictionary)
- cgf_components.crest_moving_effects_component.IMechanicStatesListenerLogic — DECLARES_METHOD → cgf_components.crest_moving_effects_component.IMechanicStatesListenerLogic.onStateTick (Runtime class dictionary)
- cgf_components.crest_moving_effects_component.IMechanicStatesListenerLogic — DECLARES_METHOD → cgf_components.crest_moving_effects_component.IMechanicStatesListenerLogic.onStateTransition (Runtime class dictionary)
- cgf_components.crest_moving_effects_component.IMechanicStatesListenerLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.crest_moving_effects_component.IVehicleMechanicsTrackerListenerLogic — DECLARES_METHOD → cgf_components.crest_moving_effects_component.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentCatching (Runtime class dictionary)
- cgf_components.crest_moving_effects_component.IVehicleMechanicsTrackerListenerLogic — DECLARES_METHOD → cgf_components.crest_moving_effects_component.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentReleasing (Runtime class dictionary)
- cgf_components.crest_moving_effects_component.IVehicleMechanicsTrackerListenerLogic — DECLARES_METHOD → cgf_components.crest_moving_effects_component.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentsUpdate (Runtime class dictionary)
- cgf_components.crest_moving_effects_component.IVehicleMechanicsTrackerListenerLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components.crest_moving_effects_component.Sound3DComponent — DECLARES_METHOD → cgf_components.crest_moving_effects_component.Sound3DComponent.isPlaying (Runtime class dictionary)
- cgf_components.crest_moving_effects_component.Sound3DComponent — DECLARES_METHOD → cgf_components.crest_moving_effects_component.Sound3DComponent.play (Runtime class dictionary)
- cgf_components.crest_moving_effects_component.Sound3DComponent — DECLARES_METHOD → cgf_components.crest_moving_effects_component.Sound3DComponent.stop (Runtime class dictionary)
- cgf_components.crest_moving_effects_component.Sound3DComponent — DECLARES_PROPERTY → cgf_components.crest_moving_effects_component.Sound3DComponent.objectName (Runtime property descriptor)
- cgf_components.crest_moving_effects_component.Sound3DComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- cgf_components.crest_moving_effects_component — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- cgf_components.crest_moving_effects_component — IMPORTS → CGF (Runtime module namespace reference)
- cgf_components.crest_moving_effects_component — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:25Z | runtime_introspection | Read-only REPL inventory: 34 symbols and 35 relationships.
