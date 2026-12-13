# resource_well.gui.feature.resources_sort runtime API

- Module: resource_well.gui.feature.resources_sort
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:36Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### resource_well.gui.feature.resources_sort

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "CURRENCIES_CONSTANTS", 
    "Currency", 
    "GUI_NATIONS", 
    "NONE_NATION_NAME", 
    "ResourceType", 
    "_CURRENCY_ORDER", 
    "_NATIONS_ORDER", 
    "_NO_NATION_INDEX", 
    "_RESOURCE_SORTERS", 
    "_RESOURCE_TYPE_ORDER", 
    "absolute_import", 
    "getSorterByResourceType", 
    "sortAnyResource", 
    "sortBlueprintsResource", 
    "sortByResourceType", 
    "sortCurrencyResource", 
    "typing"
  ]
}

### resource_well.gui.feature.resources_sort.CURRENCIES_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "BPBIT", 
    "BPCOIN", 
    "BPCOIN_COLOR", 
    "BPCOIN_INDEX", 
    "BRCOIN", 
    "CREDITS", 
    "CREDITS_COLOR", 
    "CREDITS_INDEX", 
    "CRYSTAL", 
    "CRYSTAL_COLOR", 
    "CRYSTAL_INDEX", 
    "EQUIP_COIN", 
    "EQUIP_COIN_COLOR", 
    "EQUIP_COIN_INDEX", 
    "ERROR", 
    "EVENT_COIN", 
    "EVENT_COIN_COLOR", 
    "EVENT_COIN_INDEX", 
    "FREE_XP", 
    "GOLD", 
    "GOLD_BIG_COLOR", 
    "GOLD_COLOR", 
    "GOLD_INDEX", 
    "SINGAPORE_ALTERNATIVE_CURRENCIES_SET", 
    "WDR_COIN", 
    "WDR_COIN_COLOR", 
    "XP_COST"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### resource_well.gui.feature.resources_sort.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### resource_well.gui.feature.resources_sort.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resources_sort.Currency"
}

### resource_well.gui.feature.resources_sort.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resources_sort.Currency"
}

### resource_well.gui.feature.resources_sort.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resources_sort.Currency"
}

### resource_well.gui.feature.resources_sort.NONE_NATION_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### resource_well.gui.feature.resources_sort.ResourceType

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

### resource_well.gui.feature.resources_sort.ResourceType.getMember

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.feature.resources_sort.ResourceType"
}

### resource_well.gui.feature.resources_sort._NO_NATION_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### resource_well.gui.feature.resources_sort.getSorterByResourceType

- Kind: function
- Signature: (resourceType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.feature.resources_sort.sortAnyResource

- Kind: function
- Signature: (resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.feature.resources_sort.sortBlueprintsResource

- Kind: function
- Signature: (resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.feature.resources_sort.sortByResourceType

- Kind: function
- Signature: (resourceType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### resource_well.gui.feature.resources_sort.sortCurrencyResource

- Kind: function
- Signature: (resource)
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

- resource_well.gui.feature.resources_sort.CURRENCIES_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- resource_well.gui.feature.resources_sort.Currency — DECLARES_METHOD → resource_well.gui.feature.resources_sort.Currency.convertExternal (Runtime class dictionary)
- resource_well.gui.feature.resources_sort.Currency — DECLARES_METHOD → resource_well.gui.feature.resources_sort.Currency.currencyExternalName (Runtime class dictionary)
- resource_well.gui.feature.resources_sort.Currency — DECLARES_METHOD → resource_well.gui.feature.resources_sort.Currency.currencyInternalName (Runtime class dictionary)
- resource_well.gui.feature.resources_sort.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- resource_well.gui.feature.resources_sort.ResourceType — DECLARES_METHOD → resource_well.gui.feature.resources_sort.ResourceType.getMember (Runtime class dictionary)
- resource_well.gui.feature.resources_sort.ResourceType — INHERITS → enum.Enum (Runtime class __bases__)
- resource_well.gui.feature.resources_sort — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:36Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 8 relationships.
