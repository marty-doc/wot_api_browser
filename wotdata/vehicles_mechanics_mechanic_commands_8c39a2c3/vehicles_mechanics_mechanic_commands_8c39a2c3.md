# vehicles.mechanics.mechanic_commands runtime API

- Module: vehicles.mechanics.mechanic_commands
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:48Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### vehicles.mechanics.mechanic_commands

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "IMechanicCommandsComponent", 
    "IMechanicCommandsEvents", 
    "IMechanicCommandsListener", 
    "IMechanicCommandsListenerLogic", 
    "MechanicCommandsEvents", 
    "absolute_import", 
    "activateEventsContainer", 
    "createMechanicCommandsEvents", 
    "mechanic_events", 
    "mechanic_interfaces", 
    "typing"
  ]
}

### vehicles.mechanics.mechanic_commands.IMechanicCommandsComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "commandsEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.mechanic_commands.IMechanicCommandsComponent.commandsEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.mechanic_commands.IMechanicCommandsComponent"
}

### vehicles.mechanics.mechanic_commands.IMechanicCommandsEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "events_containers.common.containers.interfaces.IClientEventsContainer", 
    "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsEventsLogic"
  ]
}

### vehicles.mechanics.mechanic_commands.IMechanicCommandsListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "events_containers.common.containers.interfaces.IClientEventsContainerListener", 
    "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsListenerLogic"
  ]
}

### vehicles.mechanics.mechanic_commands.IMechanicCommandsListenerLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "onMechanicCommand"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.mechanic_commands.IMechanicCommandsListenerLogic.onMechanicCommand

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_commands.IMechanicCommandsListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "command"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_commands/mechanic_interfaces.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_commands.MechanicCommandsEvents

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

### vehicles.mechanics.mechanic_commands.MechanicCommandsEvents._createEventsDebugger

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_commands.MechanicCommandsEvents", 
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

### vehicles.mechanics.mechanic_commands.MechanicCommandsEvents._getComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_commands.MechanicCommandsEvents", 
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

### vehicles.mechanics.mechanic_commands.MechanicCommandsEvents.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_commands.MechanicCommandsEvents", 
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

### vehicles.mechanics.mechanic_commands.MechanicCommandsEvents.processMechanicCommand

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_commands.MechanicCommandsEvents", 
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

### vehicles.mechanics.mechanic_commands.activateEventsContainer

- Kind: function
- Signature: (withDebug=True, withCGF=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "withDebug", 
      "withCGF"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/events_containers/common/container_wrappers.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_commands.createMechanicCommandsEvents

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/container_wrappers.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicles.mechanics.mechanic_commands.IMechanicCommandsComponent — DECLARES_PROPERTY → vehicles.mechanics.mechanic_commands.IMechanicCommandsComponent.commandsEvents (Runtime property descriptor)
- vehicles.mechanics.mechanic_commands.IMechanicCommandsComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_commands.IMechanicCommandsEvents — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- vehicles.mechanics.mechanic_commands.IMechanicCommandsEvents — INHERITS → vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsEventsLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_commands.IMechanicCommandsListenerLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_commands.IMechanicCommandsListenerLogic.onMechanicCommand (Runtime class dictionary)
- vehicles.mechanics.mechanic_commands.IMechanicCommandsListenerLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_commands.IMechanicCommandsListener — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- vehicles.mechanics.mechanic_commands.IMechanicCommandsListener — INHERITS → vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsListenerLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_commands.MechanicCommandsEvents — DECLARES_METHOD → vehicles.mechanics.mechanic_commands.MechanicCommandsEvents._createEventsDebugger (Runtime class dictionary)
- vehicles.mechanics.mechanic_commands.MechanicCommandsEvents — DECLARES_METHOD → vehicles.mechanics.mechanic_commands.MechanicCommandsEvents._getComponent (Runtime class dictionary)
- vehicles.mechanics.mechanic_commands.MechanicCommandsEvents — DECLARES_METHOD → vehicles.mechanics.mechanic_commands.MechanicCommandsEvents.destroy (Runtime class dictionary)
- vehicles.mechanics.mechanic_commands.MechanicCommandsEvents — DECLARES_METHOD → vehicles.mechanics.mechanic_commands.MechanicCommandsEvents.processMechanicCommand (Runtime class dictionary)
- vehicles.mechanics.mechanic_commands.MechanicCommandsEvents — INHERITS → events_containers.common.containers.events.ClientEventsContainer (Runtime class __bases__)
- vehicles.mechanics.mechanic_commands.MechanicCommandsEvents — INHERITS → vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsEventsLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_commands — IMPORTS → typing (Runtime module namespace reference)
- vehicles.mechanics.mechanic_commands — IMPORTS → vehicles.mechanics.mechanic_commands.mechanic_events (Runtime module namespace reference)
- vehicles.mechanics.mechanic_commands — IMPORTS → vehicles.mechanics.mechanic_commands.mechanic_interfaces (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:48Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 17 relationships.
