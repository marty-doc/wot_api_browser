# gui.shared.gui_items.vehicle_mechanics.interfaces runtime API

- Module: gui.shared.gui_items.vehicle_mechanics.interfaces
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:46:04Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.vehicle_mechanics.interfaces

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "IMechanicFactory", 
    "Optional", 
    "Set", 
    "absolute_import", 
    "typing"
  ]
}

### gui.shared.gui_items.vehicle_mechanics.interfaces.IMechanicFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getMechanics"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.vehicle_mechanics.interfaces.IMechanicFactory.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.vehicle_mechanics.interfaces.IMechanicFactory", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "guiItem", 
      "vehDescr", 
      "mechanics", 
      "withOverrides"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_mechanics/interfaces.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.vehicle_mechanics.interfaces.Set

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.set", 
    "typing.MutableSet"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.gui_items.vehicle_mechanics.interfaces.IMechanicFactory — DECLARES_METHOD → gui.shared.gui_items.vehicle_mechanics.interfaces.IMechanicFactory.getMechanics (Runtime class dictionary)
- gui.shared.gui_items.vehicle_mechanics.interfaces.IMechanicFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.interfaces.Set — INHERITS → __builtin__.set (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.interfaces.Set — INHERITS → typing.MutableSet (Runtime class __bases__)
- gui.shared.gui_items.vehicle_mechanics.interfaces — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:46:04Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 5 relationships.
