# resource_well.gui.impl.gen.view_models.views.lobby.enums runtime API

- Module: resource_well.gui.impl.gen.view_models.views.lobby.enums
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:39Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### resource_well.gui.impl.gen.view_models.views.lobby.enums

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "Enum", 
    "EventMode"
  ]
}

### resource_well.gui.impl.gen.view_models.views.lobby.enums.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### resource_well.gui.impl.gen.view_models.views.lobby.enums.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.impl.gen.view_models.views.lobby.enums.Enum"
}

### resource_well.gui.impl.gen.view_models.views.lobby.enums.EventMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ONE_SERIAL_PRODUCT", 
    "SEQUENTIAL_PRODUCT", 
    "TWO_PARALLEL_PRODUCTS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- resource_well.gui.impl.gen.view_models.views.lobby.enums.Enum — DECLARES_METHOD → resource_well.gui.impl.gen.view_models.views.lobby.enums.Enum._convert (Runtime class dictionary)
- resource_well.gui.impl.gen.view_models.views.lobby.enums.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- resource_well.gui.impl.gen.view_models.views.lobby.enums.EventMode — INHERITS → enum.Enum (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:39Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 3 relationships.
