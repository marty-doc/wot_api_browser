# vehicles.mechanics.mechanic_commands runtime API

- Module: vehicles.mechanics.mechanic_commands
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:46Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### vehicles.mechanics.mechanic_commands

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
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
  "attribute_count": 5, 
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
  "attribute_count": 2, 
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
  "attribute_count": 2, 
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
  "attribute_count": 5, 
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
  "owner_class": "vehicles.mechanics.mechanic_commands.IMechanicCommandsListenerLogic"
}

### vehicles.mechanics.mechanic_commands.MechanicCommandsEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "vehicles.mechanics.mechanic_commands.MechanicCommandsEvents"
}

### vehicles.mechanics.mechanic_commands.MechanicCommandsEvents._getComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_commands.MechanicCommandsEvents"
}

### vehicles.mechanics.mechanic_commands.MechanicCommandsEvents.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_commands.MechanicCommandsEvents"
}

### vehicles.mechanics.mechanic_commands.MechanicCommandsEvents.processMechanicCommand

- Kind: method
- Signature: (self, command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_commands.MechanicCommandsEvents"
}

### vehicles.mechanics.mechanic_commands.activateEventsContainer

- Kind: function
- Signature: (withDebug=True, withCGF=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicles.mechanics.mechanic_commands.createMechanicCommandsEvents

- Kind: function
- Signature: (*args, **kwargs)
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

- 2026-12-13T12:37:46Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 17 relationships.
