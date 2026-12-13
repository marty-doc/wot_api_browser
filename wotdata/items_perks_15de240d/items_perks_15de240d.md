# items.perks runtime API

- Module: items.perks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:47Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### items.perks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "Cache", 
    "ITEM_DEFS_PATH", 
    "PerksCashe", 
    "_PERK_XML_PATH", 
    "absolute_import", 
    "g_cache", 
    "init", 
    "readPerksCacheFromXML"
  ]
}

### items.perks.Cache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_Cache__perks", 
    "initPerks", 
    "perks"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.perks.Cache.initPerks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.perks.Cache"
}

### items.perks.Cache.perks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.perks.Cache"
}

### items.perks.ITEM_DEFS_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.perks.PerksCashe

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "validatePerk"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### items.perks.PerksCashe.validatePerk

- Kind: method
- Signature: (self, perkID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.perks.PerksCashe"
}

### items.perks._PERK_XML_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.perks.init

- Kind: function
- Signature: (preloadEverything)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.perks.readPerksCacheFromXML

- Kind: function
- Signature: (cache, folder)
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

- items.perks.Cache — DECLARES_METHOD → items.perks.Cache.initPerks (Runtime class dictionary)
- items.perks.Cache — DECLARES_PROPERTY → items.perks.Cache.perks (Runtime property descriptor)
- items.perks.Cache — INHERITS → __builtin__.object (Runtime class __bases__)
- items.perks.PerksCashe — DECLARES_METHOD → items.perks.PerksCashe.validatePerk (Runtime class dictionary)
- items.perks.PerksCashe — INHERITS → __builtin__.dict (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:47Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 5 relationships.
