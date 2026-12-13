# BonusCaps runtime API

- Module: BonusCaps
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:38:19Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### BonusCaps

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BonusCapsConfig", 
    "BonusCapsConst", 
    "Dict", 
    "FrozenSet", 
    "Optional", 
    "Set", 
    "absolute_import"
  ]
}

### BonusCaps.BonusCapsConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_BonusCapsConfig__OPERATIONS", 
    "_BonusCapsConfig__config", 
    "_BonusCapsConfig__performOperations", 
    "getModifiedBonusCaps"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### BonusCaps.BonusCapsConfig._BonusCapsConfig__performOperations

- Kind: method
- Signature: (self, arenaBonusType, defaultBonusCaps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BonusCaps.BonusCapsConfig"
}

### BonusCaps.BonusCapsConfig.getModifiedBonusCaps

- Kind: method
- Signature: (self, arenaBonusType, defaultBonusCaps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "BonusCaps.BonusCapsConfig"
}

### BonusCaps.BonusCapsConst

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ADD", 
    "CONFIG_NAME", 
    "OVERRIDE", 
    "REMOVE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### BonusCaps.Dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### BonusCaps.FrozenSet

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.frozenset", 
    "typing.AbstractSet"
  ]
}

### BonusCaps.Set

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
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

- BonusCaps.BonusCapsConfig — DECLARES_METHOD → BonusCaps.BonusCapsConfig._BonusCapsConfig__performOperations (Runtime class dictionary)
- BonusCaps.BonusCapsConfig — DECLARES_METHOD → BonusCaps.BonusCapsConfig.getModifiedBonusCaps (Runtime class dictionary)
- BonusCaps.BonusCapsConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- BonusCaps.BonusCapsConst — INHERITS → __builtin__.object (Runtime class __bases__)
- BonusCaps.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- BonusCaps.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- BonusCaps.FrozenSet — INHERITS → __builtin__.frozenset (Runtime class __bases__)
- BonusCaps.FrozenSet — INHERITS → typing.AbstractSet (Runtime class __bases__)
- BonusCaps.Set — INHERITS → __builtin__.set (Runtime class __bases__)
- BonusCaps.Set — INHERITS → typing.MutableSet (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:19Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 10 relationships.
