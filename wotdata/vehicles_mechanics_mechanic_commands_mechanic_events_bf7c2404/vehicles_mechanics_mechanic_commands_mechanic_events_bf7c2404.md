# vehicles.mechanics.mechanic_commands.mechanic_events runtime API

- Module: vehicles.mechanics.mechanic_commands.mechanic_events
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:48Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### vehicles.mechanics.mechanic_commands.mechanic_events

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ClientComponentEventsDebugger", 
    "ClientEventsContainer", 
    "IMechanicCommandsEventsLogic", 
    "MechanicCommandsEvents", 
    "MechanicCommandsEventsDebugger", 
    "absolute_import", 
    "typing", 
    "weakref"
  ]
}

### vehicles.mechanics.mechanic_commands.mechanic_events.ClientComponentEventsDebugger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_EVENTS_DEBUG_PREFIX", 
    "_getDebugPrefix"
  ], 
  "bases": [
    "events_containers.common.containers.events.ClientEventsContainerDebugger"
  ]
}

### vehicles.mechanics.mechanic_commands.mechanic_events.ClientComponentEventsDebugger._getDebugPrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_commands.mechanic_events.ClientComponentEventsDebugger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/components/common/events.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_commands.mechanic_events.ClientEventsContainer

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

### vehicles.mechanics.mechanic_commands.mechanic_events.ClientEventsContainer._createCoreIntegration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_commands.mechanic_events.ClientEventsContainer", 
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

### vehicles.mechanics.mechanic_commands.mechanic_events.ClientEventsContainer._createEventsDebugger

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_commands.mechanic_events.ClientEventsContainer", 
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

### vehicles.mechanics.mechanic_commands.mechanic_events.ClientEventsContainer._createLateEvent

- Kind: method
- Signature: (self, lateCallback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_commands.mechanic_events.ClientEventsContainer", 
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

### vehicles.mechanics.mechanic_commands.mechanic_events.ClientEventsContainer._createTimeIntervalEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_commands.mechanic_events.ClientEventsContainer", 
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

### vehicles.mechanics.mechanic_commands.mechanic_events.ClientEventsContainer.hasListeners

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.mechanic_commands.mechanic_events.ClientEventsContainer"
}

### vehicles.mechanics.mechanic_commands.mechanic_events.IMechanicCommandsEventsLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "onMechanicCommand", 
    "processMechanicCommand"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.mechanic_commands.mechanic_events.IMechanicCommandsEventsLogic.processMechanicCommand

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_commands.mechanic_events.IMechanicCommandsEventsLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_commands/mechanic_interfaces.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_commands.mechanic_events.MechanicCommandsEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_createEventsDebugger", 
    "_getComponent", 
    "destroy", 
    "processMechanicCommand"
  ], 
  "bases": [
    "events_containers.common.containers.events.ClientEventsContainer", 
    "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsEventsLogic"
  ]
}

### vehicles.mechanics.mechanic_commands.mechanic_events.MechanicCommandsEvents._createEventsDebugger

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_commands.mechanic_events.MechanicCommandsEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_commands/mechanic_events.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_commands.mechanic_events.MechanicCommandsEvents._getComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_commands.mechanic_events.MechanicCommandsEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_commands/mechanic_events.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_commands.mechanic_events.MechanicCommandsEvents.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_commands.mechanic_events.MechanicCommandsEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_commands/mechanic_events.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_commands.mechanic_events.MechanicCommandsEvents.processMechanicCommand

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_commands.mechanic_events.MechanicCommandsEvents", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_commands/mechanic_events.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_commands.mechanic_events.MechanicCommandsEventsDebugger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_EVENTS_DEBUG_PREFIX"
  ], 
  "bases": [
    "events_containers.components.common.events.ClientComponentEventsDebugger"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicles.mechanics.mechanic_commands.mechanic_events.ClientComponentEventsDebugger — DECLARES_METHOD → vehicles.mechanics.mechanic_commands.mechanic_events.ClientComponentEventsDebugger._getDebugPrefix (Runtime class dictionary)
- vehicles.mechanics.mechanic_commands.mechanic_events.ClientComponentEventsDebugger — INHERITS → events_containers.common.containers.events.ClientEventsContainerDebugger (Runtime class __bases__)
- vehicles.mechanics.mechanic_commands.mechanic_events.ClientEventsContainer — DECLARES_METHOD → vehicles.mechanics.mechanic_commands.mechanic_events.ClientEventsContainer._createCoreIntegration (Runtime class dictionary)
- vehicles.mechanics.mechanic_commands.mechanic_events.ClientEventsContainer — DECLARES_METHOD → vehicles.mechanics.mechanic_commands.mechanic_events.ClientEventsContainer._createEventsDebugger (Runtime class dictionary)
- vehicles.mechanics.mechanic_commands.mechanic_events.ClientEventsContainer — DECLARES_METHOD → vehicles.mechanics.mechanic_commands.mechanic_events.ClientEventsContainer._createLateEvent (Runtime class dictionary)
- vehicles.mechanics.mechanic_commands.mechanic_events.ClientEventsContainer — DECLARES_METHOD → vehicles.mechanics.mechanic_commands.mechanic_events.ClientEventsContainer._createTimeIntervalEvent (Runtime class dictionary)
- vehicles.mechanics.mechanic_commands.mechanic_events.ClientEventsContainer — DECLARES_PROPERTY → vehicles.mechanics.mechanic_commands.mechanic_events.ClientEventsContainer.hasListeners (Runtime property descriptor)
- vehicles.mechanics.mechanic_commands.mechanic_events.ClientEventsContainer — INHERITS → events_container.EventsContainer (Runtime class __bases__)
- vehicles.mechanics.mechanic_commands.mechanic_events.ClientEventsContainer — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- vehicles.mechanics.mechanic_commands.mechanic_events.IMechanicCommandsEventsLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_commands.mechanic_events.IMechanicCommandsEventsLogic.processMechanicCommand (Runtime class dictionary)
- vehicles.mechanics.mechanic_commands.mechanic_events.IMechanicCommandsEventsLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_commands.mechanic_events.MechanicCommandsEventsDebugger — INHERITS → events_containers.components.common.events.ClientComponentEventsDebugger (Runtime class __bases__)
- vehicles.mechanics.mechanic_commands.mechanic_events.MechanicCommandsEvents — DECLARES_METHOD → vehicles.mechanics.mechanic_commands.mechanic_events.MechanicCommandsEvents._createEventsDebugger (Runtime class dictionary)
- vehicles.mechanics.mechanic_commands.mechanic_events.MechanicCommandsEvents — DECLARES_METHOD → vehicles.mechanics.mechanic_commands.mechanic_events.MechanicCommandsEvents._getComponent (Runtime class dictionary)
- vehicles.mechanics.mechanic_commands.mechanic_events.MechanicCommandsEvents — DECLARES_METHOD → vehicles.mechanics.mechanic_commands.mechanic_events.MechanicCommandsEvents.destroy (Runtime class dictionary)
- vehicles.mechanics.mechanic_commands.mechanic_events.MechanicCommandsEvents — DECLARES_METHOD → vehicles.mechanics.mechanic_commands.mechanic_events.MechanicCommandsEvents.processMechanicCommand (Runtime class dictionary)
- vehicles.mechanics.mechanic_commands.mechanic_events.MechanicCommandsEvents — INHERITS → events_containers.common.containers.events.ClientEventsContainer (Runtime class __bases__)
- vehicles.mechanics.mechanic_commands.mechanic_events.MechanicCommandsEvents — INHERITS → vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsEventsLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_commands.mechanic_events — IMPORTS → typing (Runtime module namespace reference)
- vehicles.mechanics.mechanic_commands.mechanic_events — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:48Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 20 relationships.
