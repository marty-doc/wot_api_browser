# battle_modifiers_ext.modification_cache.modification_cache runtime API

- Module: battle_modifiers_ext.modification_cache.modification_cache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:47Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### battle_modifiers_ext.modification_cache.modification_cache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "Any", 
    "ModificationCache", 
    "Optional", 
    "absolute_import", 
    "deque"
  ]
}

### battle_modifiers_ext.modification_cache.modification_cache.ModificationCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "DEFAULT_LAYER_COUNT", 
    "_addLayer", 
    "_layerIdQueue", 
    "_maxLayerCount", 
    "_modifications", 
    "clear"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_modifiers_ext.modification_cache.modification_cache.ModificationCache._addLayer

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.modification_cache.ModificationCache"
}

### battle_modifiers_ext.modification_cache.modification_cache.ModificationCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.modification_cache.ModificationCache"
}

### battle_modifiers_ext.modification_cache.modification_cache.deque

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

deque([iterable[, maxlen]]) --> deque object

Build an ordered collection with optimized access from its endpoints.

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "append", 
    "appendleft", 
    "clear", 
    "count", 
    "extend", 
    "extendleft", 
    "maxlen", 
    "pop", 
    "popleft", 
    "remove", 
    "reverse", 
    "rotate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- battle_modifiers_ext.modification_cache.modification_cache.ModificationCache — DECLARES_METHOD → battle_modifiers_ext.modification_cache.modification_cache.ModificationCache._addLayer (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.modification_cache.ModificationCache — DECLARES_METHOD → battle_modifiers_ext.modification_cache.modification_cache.ModificationCache.clear (Runtime class dictionary)
- battle_modifiers_ext.modification_cache.modification_cache.ModificationCache — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_modifiers_ext.modification_cache.modification_cache.deque — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:47Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 4 relationships.
