# vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_interfaces runtime API

- Module: vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_interfaces
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:39Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_interfaces

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ISightPointerStatesEvents", 
    "absolute_import"
  ]
}

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_interfaces.ISightPointerStatesEvents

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

### vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_interfaces.ISightPointerStatesEvents.updateComponentParams

- Kind: method
- Signature: (self, maxAngle, minAngle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_interfaces.ISightPointerStatesEvents", 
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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_interfaces.ISightPointerStatesEvents — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_interfaces.ISightPointerStatesEvents.updateComponentParams (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_interfaces.ISightPointerStatesEvents — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:39Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 2 relationships.
