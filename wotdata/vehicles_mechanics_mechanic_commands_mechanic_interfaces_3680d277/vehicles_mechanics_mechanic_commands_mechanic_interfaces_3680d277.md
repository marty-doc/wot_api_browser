# vehicles.mechanics.mechanic_commands.mechanic_interfaces runtime API

- Module: vehicles.mechanics.mechanic_commands.mechanic_interfaces
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:48Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### vehicles.mechanics.mechanic_commands.mechanic_interfaces

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "IClientEventsContainer", 
    "IClientEventsContainerListener", 
    "IMechanicCommandsComponent", 
    "IMechanicCommandsEvents", 
    "IMechanicCommandsEventsLogic", 
    "IMechanicCommandsListener", 
    "IMechanicCommandsListenerLogic", 
    "absolute_import", 
    "typing"
  ]
}

### vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "attachCFGEvents", 
    "debugEvents", 
    "destroy", 
    "hasListeners", 
    "lateSubscribe", 
    "onEventsContainerDestroy", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer.attachCFGEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/containers/interfaces.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer.debugEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/containers/interfaces.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/containers/interfaces.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer.hasListeners

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer"
}

### vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer.lateSubscribe

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/containers/interfaces.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer.unsubscribe

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/containers/interfaces.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainerListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "lateSubscribeTo", 
    "subscribeTo", 
    "unsubscribeFrom"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainerListener.lateSubscribeTo

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainerListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "events"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/containers/interfaces.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainerListener.subscribeTo

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainerListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "events"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/containers/interfaces.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainerListener.unsubscribeFrom

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainerListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "events"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/containers/interfaces.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent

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

### vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent.commandsEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent"
}

### vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsEvents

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

### vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsEventsLogic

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

### vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsEventsLogic.processMechanicCommand

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsEventsLogic", 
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

### vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsListener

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

### vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsListenerLogic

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

### vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsListenerLogic.onMechanicCommand

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsListenerLogic", 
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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainerListener — DECLARES_METHOD → vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainerListener.lateSubscribeTo (Runtime class dictionary)
- vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainerListener — DECLARES_METHOD → vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainerListener.subscribeTo (Runtime class dictionary)
- vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainerListener — DECLARES_METHOD → vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainerListener.unsubscribeFrom (Runtime class dictionary)
- vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainerListener — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer — DECLARES_METHOD → vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer.attachCFGEvents (Runtime class dictionary)
- vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer — DECLARES_METHOD → vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer.debugEvents (Runtime class dictionary)
- vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer — DECLARES_METHOD → vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer.destroy (Runtime class dictionary)
- vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer — DECLARES_METHOD → vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer.lateSubscribe (Runtime class dictionary)
- vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer — DECLARES_METHOD → vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer.unsubscribe (Runtime class dictionary)
- vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer — DECLARES_PROPERTY → vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer.hasListeners (Runtime property descriptor)
- vehicles.mechanics.mechanic_commands.mechanic_interfaces.IClientEventsContainer — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent — DECLARES_PROPERTY → vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent.commandsEvents (Runtime property descriptor)
- vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsEventsLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsEventsLogic.processMechanicCommand (Runtime class dictionary)
- vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsEventsLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsEvents — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsEvents — INHERITS → vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsEventsLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsListenerLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsListenerLogic.onMechanicCommand (Runtime class dictionary)
- vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsListenerLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsListener — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsListener — INHERITS → vehicles.mechanics.mechanic_commands.mechanic_interfaces.IMechanicCommandsListenerLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_commands.mechanic_interfaces — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:48Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 22 relationships.
