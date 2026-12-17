# vehicles.mechanics.mechanic_logging.mechanic_interfaces runtime API

- Module: vehicles.mechanics.mechanic_logging.mechanic_interfaces
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:50Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### vehicles.mechanics.mechanic_logging.mechanic_interfaces

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "IMechanicInputLoggingComponent"
  ]
}

### vehicles.mechanics.mechanic_logging.mechanic_interfaces.IMechanicInputLoggingComponent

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

### vehicles.mechanics.mechanic_logging.mechanic_interfaces.IMechanicInputLoggingComponent.getMechanicLogState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_logging.mechanic_interfaces.IMechanicInputLoggingComponent", 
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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicles.mechanics.mechanic_logging.mechanic_interfaces.IMechanicInputLoggingComponent — DECLARES_METHOD → vehicles.mechanics.mechanic_logging.mechanic_interfaces.IMechanicInputLoggingComponent.getMechanicLogState (Runtime class dictionary)
- vehicles.mechanics.mechanic_logging.mechanic_interfaces.IMechanicInputLoggingComponent — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:50Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 2 relationships.
