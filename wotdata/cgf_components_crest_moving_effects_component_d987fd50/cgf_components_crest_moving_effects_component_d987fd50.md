# cgf_components.crest_moving_effects_component runtime API

- Module: cgf_components.crest_moving_effects_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:51:30Z
- Symbols: 34
- Resources: 0

## Runtime symbols

### cgf_components.crest_moving_effects_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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
  "attribute_count": 5, 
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
  "owner_class": "cgf_components.crest_moving_effects_component.ComponentProperty", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shift"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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

### cgf_components.crest_moving_effects_component.ContainersListener.lateSubscribeTo

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.crest_moving_effects_component.ContainersListener", 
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

### cgf_components.crest_moving_effects_component.ContainersListener.subscribeTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.crest_moving_effects_component.ContainersListener", 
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

### cgf_components.crest_moving_effects_component.CrestMovingEffectsComponent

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

### cgf_components.crest_moving_effects_component.CrestMovingEffectsComponent.onMechanicComponentCatching

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.crest_moving_effects_component.CrestMovingEffectsComponent", 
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

### cgf_components.crest_moving_effects_component.CrestMovingEffectsComponent.onMechanicComponentReleasing

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.crest_moving_effects_component.CrestMovingEffectsComponent", 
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

### cgf_components.crest_moving_effects_component.CrestMovingEffectsComponent.onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.crest_moving_effects_component.CrestMovingEffectsComponent", 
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

### cgf_components.crest_moving_effects_component.Event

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

### cgf_components.crest_moving_effects_component.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.crest_moving_effects_component.Event", 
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

### cgf_components.crest_moving_effects_component.IMechanicStatesListenerLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "cgf_components.crest_moving_effects_component.IMechanicStatesListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_interfaces.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.crest_moving_effects_component.IMechanicStatesListenerLogic.onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.crest_moving_effects_component.IMechanicStatesListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_interfaces.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.crest_moving_effects_component.IMechanicStatesListenerLogic.onStateTick

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.crest_moving_effects_component.IMechanicStatesListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_interfaces.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.crest_moving_effects_component.IMechanicStatesListenerLogic.onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.crest_moving_effects_component.IMechanicStatesListenerLogic", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevState", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_interfaces.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.crest_moving_effects_component.IVehicleMechanicsTrackerListenerLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "cgf_components.crest_moving_effects_component.IVehicleMechanicsTrackerListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_trackers/tracker_interfaces.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.crest_moving_effects_component.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentReleasing

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.crest_moving_effects_component.IVehicleMechanicsTrackerListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_trackers/tracker_interfaces.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.crest_moving_effects_component.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentsUpdate

- Kind: method
- Signature: (self, components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components.crest_moving_effects_component.IVehicleMechanicsTrackerListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "components"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_trackers/tracker_interfaces.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_components.crest_moving_effects_component.Sound3DComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "cgf_components.crest_moving_effects_component.Sound3DComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isPlaying(self: Sound.Sound3DComponent) -> bool\n", 
    "kind": "native_callable"
  }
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
  "owner_class": "cgf_components.crest_moving_effects_component.Sound3DComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "play(self: Sound.Sound3DComponent) -> None\n", 
    "kind": "native_callable"
  }
}

### cgf_components.crest_moving_effects_component.Sound3DComponent.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

stop(self: Sound.Sound3DComponent) -> None


Attributes JSON:
{
  "owner_class": "cgf_components.crest_moving_effects_component.Sound3DComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "stop(self: Sound.Sound3DComponent) -> None\n", 
    "kind": "native_callable"
  }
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

### cgf_components.crest_moving_effects_component.registerComponent

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 127, 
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

- 2026-12-17T11:51:30Z | runtime_introspection | Read-only REPL inventory: 34 symbols and 35 relationships.
