# battle_modifiers_ext.modification_cache.modification_cache runtime API

- Module: battle_modifiers_ext.modification_cache.modification_cache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:48:41Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### battle_modifiers_ext.modification_cache.modification_cache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "attribute_count": 6, 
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
  "owner_class": "battle_modifiers_ext.modification_cache.modification_cache.ModificationCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "layerId", 
      "initValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/modification_cache/modification_cache.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.modification_cache.modification_cache.ModificationCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_modifiers_ext.modification_cache.modification_cache.ModificationCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/modification_cache/modification_cache.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_modifiers_ext.modification_cache.modification_cache.deque

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

deque([iterable[, maxlen]]) --> deque object

Build an ordered collection with optimized access from its endpoints.

Attributes JSON:
{
  "attribute_count": 12, 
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

- 2026-12-17T11:48:41Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 4 relationships.
