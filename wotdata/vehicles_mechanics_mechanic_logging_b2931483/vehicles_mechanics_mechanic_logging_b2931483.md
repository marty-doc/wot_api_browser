# vehicles.mechanics.mechanic_logging runtime API

- Module: vehicles.mechanics.mechanic_logging
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:47Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### vehicles.mechanics.mechanic_logging

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "IMechanicInputLoggingComponent", 
    "MechanicInputLogger", 
    "absolute_import", 
    "createMechanicInputLogger", 
    "mechanic_input_logger", 
    "mechanic_interfaces", 
    "typing"
  ]
}

### vehicles.mechanics.mechanic_logging.IMechanicInputLoggingComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getMechanicLogState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.mechanic_logging.IMechanicInputLoggingComponent.getMechanicLogState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_logging.IMechanicInputLoggingComponent"
}

### vehicles.mechanics.mechanic_logging.MechanicInputLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_INPUT_PROFILE_NAME", 
    "destroy", 
    "log", 
    "onComponentDestroyed", 
    "start"
  ], 
  "bases": [
    "events_containers.common.containers.listener.ContainersListener", 
    "events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic"
  ]
}

### vehicles.mechanics.mechanic_logging.MechanicInputLogger.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_logging.MechanicInputLogger"
}

### vehicles.mechanics.mechanic_logging.MechanicInputLogger.log

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_logging.MechanicInputLogger"
}

### vehicles.mechanics.mechanic_logging.MechanicInputLogger.onComponentDestroyed

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_logging.MechanicInputLogger"
}

### vehicles.mechanics.mechanic_logging.MechanicInputLogger.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_logging.MechanicInputLogger"
}

### vehicles.mechanics.mechanic_logging.createMechanicInputLogger

- Kind: function
- Signature: (mechanicComponent, *commands)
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

- vehicles.mechanics.mechanic_logging.IMechanicInputLoggingComponent — DECLARES_METHOD → vehicles.mechanics.mechanic_logging.IMechanicInputLoggingComponent.getMechanicLogState (Runtime class dictionary)
- vehicles.mechanics.mechanic_logging.IMechanicInputLoggingComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_logging.MechanicInputLogger — DECLARES_METHOD → vehicles.mechanics.mechanic_logging.MechanicInputLogger.destroy (Runtime class dictionary)
- vehicles.mechanics.mechanic_logging.MechanicInputLogger — DECLARES_METHOD → vehicles.mechanics.mechanic_logging.MechanicInputLogger.log (Runtime class dictionary)
- vehicles.mechanics.mechanic_logging.MechanicInputLogger — DECLARES_METHOD → vehicles.mechanics.mechanic_logging.MechanicInputLogger.onComponentDestroyed (Runtime class dictionary)
- vehicles.mechanics.mechanic_logging.MechanicInputLogger — DECLARES_METHOD → vehicles.mechanics.mechanic_logging.MechanicInputLogger.start (Runtime class dictionary)
- vehicles.mechanics.mechanic_logging.MechanicInputLogger — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- vehicles.mechanics.mechanic_logging.MechanicInputLogger — INHERITS → events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_logging — IMPORTS → typing (Runtime module namespace reference)
- vehicles.mechanics.mechanic_logging — IMPORTS → vehicles.mechanics.mechanic_logging.mechanic_input_logger (Runtime module namespace reference)
- vehicles.mechanics.mechanic_logging — IMPORTS → vehicles.mechanics.mechanic_logging.mechanic_interfaces (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:47Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 11 relationships.
