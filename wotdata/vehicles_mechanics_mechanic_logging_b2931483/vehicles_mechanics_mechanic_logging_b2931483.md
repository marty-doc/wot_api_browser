# vehicles.mechanics.mechanic_logging runtime API

- Module: vehicles.mechanics.mechanic_logging
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:50Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### vehicles.mechanics.mechanic_logging

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "attribute_count": 1, 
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
  "owner_class": "vehicles.mechanics.mechanic_logging.IMechanicInputLoggingComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_logging/mechanic_interfaces.py", 
    "first_line": 2, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_logging.MechanicInputLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "vehicles.mechanics.mechanic_logging.MechanicInputLogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_logging/mechanic_input_logger.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_logging.MechanicInputLogger.log

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_logging.MechanicInputLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### vehicles.mechanics.mechanic_logging.MechanicInputLogger.onComponentDestroyed

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_logging.MechanicInputLogger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_logging/mechanic_input_logger.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_logging.MechanicInputLogger.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_logging.MechanicInputLogger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_logging/mechanic_input_logger.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_logging.createMechanicInputLogger

- Kind: function
- Signature: (mechanicComponent, *commands)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "mechanicComponent"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_logging/__init__.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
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

- 2026-12-17T13:14:50Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 11 relationships.
