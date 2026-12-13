# resource_well.gui.feature.constants runtime API

- Module: resource_well.gui.feature.constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:36Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### resource_well.gui.feature.constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "CHANNEL_NAME_PREFIX", 
    "DEFAULT_SEASON_NUMBER", 
    "Enum", 
    "PurchaseMode", 
    "ResourceType", 
    "UNAVAILABLE_REWARD_ERROR", 
    "_logger", 
    "absolute_import", 
    "logging"
  ]
}

### resource_well.gui.feature.constants.CHANNEL_NAME_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### resource_well.gui.feature.constants.DEFAULT_SEASON_NUMBER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### resource_well.gui.feature.constants.Enum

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

### resource_well.gui.feature.constants.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.constants.Enum"
}

### resource_well.gui.feature.constants.PurchaseMode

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

### resource_well.gui.feature.constants.ResourceType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BLUEPRINTS", 
    "CURRENCY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getMember"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### resource_well.gui.feature.constants.ResourceType.getMember

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.constants.ResourceType"
}

### resource_well.gui.feature.constants.UNAVAILABLE_REWARD_ERROR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### resource_well.gui.feature.constants._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- resource_well.gui.feature.constants.Enum — DECLARES_METHOD → resource_well.gui.feature.constants.Enum._convert (Runtime class dictionary)
- resource_well.gui.feature.constants.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- resource_well.gui.feature.constants.PurchaseMode — INHERITS → enum.Enum (Runtime class __bases__)
- resource_well.gui.feature.constants.ResourceType — DECLARES_METHOD → resource_well.gui.feature.constants.ResourceType.getMember (Runtime class dictionary)
- resource_well.gui.feature.constants.ResourceType — INHERITS → enum.Enum (Runtime class __bases__)
- resource_well.gui.feature.constants — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- resource_well.gui.feature.constants — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:36Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 7 relationships.
