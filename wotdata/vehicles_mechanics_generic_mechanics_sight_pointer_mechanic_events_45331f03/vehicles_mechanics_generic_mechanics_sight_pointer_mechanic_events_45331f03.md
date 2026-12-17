# vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events runtime API

- Module: vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:39Z
- Symbols: 46
- Resources: 0

## Runtime symbols

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ClientEventsContainerDebugger", 
    "IMechanicStatesListenerLogic", 
    "ISightPointerStatesEvents", 
    "MechanicStatesEvents", 
    "SIGHT_POINTER_STATE", 
    "SightPointerEventsDebugger", 
    "SightPointerStatesCoreIntegration", 
    "SightPointerStatesEvents", 
    "VISIBILITY", 
    "VehicleComponentEventsCoreIntegration", 
    "_LERP_DURATION", 
    "_OPACITY_MAX", 
    "_OPACITY_MIN", 
    "_VAR_SECTOR_MINSIZE", 
    "absolute_import", 
    "division", 
    "eventHandler", 
    "gun_events", 
    "math", 
    "postSightPointerSectorEvent", 
    "typing"
  ]
}

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.ClientEventsContainerDebugger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "IGNORED_EVENTS", 
    "_getDebugPrefix", 
    "_shouldHandle"
  ], 
  "bases": [
    "events_debugger.EventsDebugger"
  ]
}

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.ClientEventsContainerDebugger._getDebugPrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.ClientEventsContainerDebugger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/containers/events.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.ClientEventsContainerDebugger._shouldHandle

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.ClientEventsContainerDebugger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/containers/events.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.IMechanicStatesListenerLogic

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

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.IMechanicStatesListenerLogic.onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.IMechanicStatesListenerLogic", 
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

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.IMechanicStatesListenerLogic.onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.IMechanicStatesListenerLogic", 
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

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.IMechanicStatesListenerLogic.onStateTick

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.IMechanicStatesListenerLogic", 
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

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.IMechanicStatesListenerLogic.onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.IMechanicStatesListenerLogic", 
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

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.ISightPointerStatesEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "updateComponentParams"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.ISightPointerStatesEvents.updateComponentParams

- Kind: method
- Signature: (self, maxAngle, minAngle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.ISightPointerStatesEvents", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "maxAngle", 
      "minAngle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/sight_pointer/mechanic_interfaces.py", 
    "first_line": 5, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents._MechanicStatesEvents__lateStateObservation

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_events.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents._MechanicStatesEvents__lateStatePrepared

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_events.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents._MechanicStatesEvents__tickState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_events.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents._createEventsDebugger

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_events.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents._getComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_events.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents._isStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevState", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_events.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_events.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents.lateSubscribe

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_events.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents.processStatePrepared

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_events.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents.updateMechanicState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_events.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SIGHT_POINTER_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ACTIVE", 
    "COOLDOWN", 
    "DISABLED", 
    "PREPARING", 
    "READY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerEventsDebugger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "IGNORED_EVENTS", 
    "_EVENTS_DEBUG_PREFIX"
  ], 
  "bases": [
    "events_containers.common.containers.events.ClientEventsContainerDebugger"
  ]
}

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_SightPointerStatesCoreIntegration__calcOpacity", 
    "_SightPointerStatesCoreIntegration__postMinSizeEvent", 
    "_SightPointerStatesCoreIntegration__postSectorLerpEvent", 
    "_SightPointerStatesCoreIntegration__updateSector", 
    "onEventsContainerDestroy", 
    "onStateObservation", 
    "onStatePrepared", 
    "updateComponentParams"
  ], 
  "bases": [
    "vehicles.components.component_events.VehicleComponentEventsCoreIntegration", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration._SightPointerStatesCoreIntegration__calcOpacity

- Kind: method
- Signature: (self, angleDeg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "angleDeg"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/sight_pointer/mechanic_events.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration._SightPointerStatesCoreIntegration__postMinSizeEvent

- Kind: method
- Signature: (self, distance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "distance"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/sight_pointer/mechanic_events.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration._SightPointerStatesCoreIntegration__postSectorLerpEvent

- Kind: method
- Signature: (self, targetWidth, targetDistance, targetOpacity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "targetWidth", 
      "targetDistance", 
      "targetOpacity"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/sight_pointer/mechanic_events.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration._SightPointerStatesCoreIntegration__updateSector

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/sight_pointer/mechanic_events.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration.onEventsContainerDestroy

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "events"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/sight_pointer/mechanic_events.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration.onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/sight_pointer/mechanic_events.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration.onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/sight_pointer/mechanic_events.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration.updateComponentParams

- Kind: method
- Signature: (self, maxAngle, minAngle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "maxAngle", 
      "minAngle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/sight_pointer/mechanic_events.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_createCoreIntegration", 
    "_createEventsDebugger", 
    "updateComponentParams"
  ], 
  "bases": [
    "vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents", 
    "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_interfaces.ISightPointerStatesEvents"
  ]
}

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesEvents._createCoreIntegration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/sight_pointer/mechanic_events.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesEvents._createEventsDebugger

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/sight_pointer/mechanic_events.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesEvents.updateComponentParams

- Kind: method
- Signature: (self, maxAngle, minAngle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesEvents", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "maxAngle", 
      "minAngle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/sight_pointer/mechanic_events.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.VISIBILITY

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "MAX_RADIUS", 
    "MIN_RADIUS"
  ], 
  "bases": []
}

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.VehicleComponentEventsCoreIntegration

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_attachToEventsContainer"
  ], 
  "bases": [
    "events_containers.common.containers.events.ClientEventsContainerCoreIntegration"
  ]
}

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.VehicleComponentEventsCoreIntegration._attachToEventsContainer

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.VehicleComponentEventsCoreIntegration", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "events"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/component_events.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events._LERP_DURATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events._OPACITY_MAX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events._OPACITY_MIN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events._VAR_SECTOR_MINSIZE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.eventHandler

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

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.postSightPointerSectorEvent

- Kind: function
- Signature: (spaceID, entityID, slotName, targetWidth, targetDistance, targetOpacity, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "spaceID", 
      "entityID", 
      "slotName", 
      "targetWidth", 
      "targetDistance", 
      "targetOpacity", 
      "duration"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/cgf_events/mechanics_events.py", 
    "first_line": 7, 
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

- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.ClientEventsContainerDebugger — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.ClientEventsContainerDebugger._getDebugPrefix (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.ClientEventsContainerDebugger — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.ClientEventsContainerDebugger._shouldHandle (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.ClientEventsContainerDebugger — INHERITS → events_debugger.EventsDebugger (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.IMechanicStatesListenerLogic — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.IMechanicStatesListenerLogic.onStateObservation (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.IMechanicStatesListenerLogic — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.IMechanicStatesListenerLogic.onStatePrepared (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.IMechanicStatesListenerLogic — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.IMechanicStatesListenerLogic.onStateTick (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.IMechanicStatesListenerLogic — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.IMechanicStatesListenerLogic.onStateTransition (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.IMechanicStatesListenerLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.ISightPointerStatesEvents — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.ISightPointerStatesEvents.updateComponentParams (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.ISightPointerStatesEvents — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents._MechanicStatesEvents__lateStateObservation (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents._MechanicStatesEvents__lateStatePrepared (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents._MechanicStatesEvents__tickState (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents._createEventsDebugger (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents._getComponent (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents._isStateTransition (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents.destroy (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents.lateSubscribe (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents.processStatePrepared (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents.updateMechanicState (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents — INHERITS → events_containers.common.containers.events.ClientEventsContainer (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.MechanicStatesEvents — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SIGHT_POINTER_STATE — INHERITS → enum.IntEnum (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerEventsDebugger — INHERITS → events_containers.common.containers.events.ClientEventsContainerDebugger (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration._SightPointerStatesCoreIntegration__calcOpacity (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration._SightPointerStatesCoreIntegration__postMinSizeEvent (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration._SightPointerStatesCoreIntegration__postSectorLerpEvent (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration._SightPointerStatesCoreIntegration__updateSector (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration.onEventsContainerDestroy (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration.onStateObservation (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration.onStatePrepared (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration.updateComponentParams (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration — INHERITS → vehicles.components.component_events.VehicleComponentEventsCoreIntegration (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesCoreIntegration — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesEvents — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesEvents._createCoreIntegration (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesEvents — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesEvents._createEventsDebugger (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesEvents — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesEvents.updateComponentParams (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesEvents — INHERITS → vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_interfaces.ISightPointerStatesEvents (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.SightPointerStatesEvents — INHERITS → vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.VehicleComponentEventsCoreIntegration — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.VehicleComponentEventsCoreIntegration._attachToEventsContainer (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events.VehicleComponentEventsCoreIntegration — INHERITS → events_containers.common.containers.events.ClientEventsContainerCoreIntegration (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events — IMPORTS → cgf_events.gun_events (Runtime module namespace reference)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events — IMPORTS → math (Runtime module namespace reference)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:39Z | runtime_introspection | Read-only REPL inventory: 46 symbols and 44 relationships.
