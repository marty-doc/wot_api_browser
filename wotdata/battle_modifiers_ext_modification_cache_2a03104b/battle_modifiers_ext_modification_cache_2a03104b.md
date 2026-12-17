# battle_modifiers_ext.modification_cache runtime API

- Module: battle_modifiers_ext.modification_cache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:48:40Z
- Symbols: 2
- Resources: 0

## Runtime symbols

### battle_modifiers_ext.modification_cache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "absolute_import", 
    "constants_modifications", 
    "init", 
    "modification_cache", 
    "vehicle_modifications"
  ]
}

### battle_modifiers_ext.modification_cache.init

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/modification_cache/__init__.py", 
    "first_line": 6, 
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

- battle_modifiers_ext.modification_cache — IMPORTS → battle_modifiers_ext.modification_cache.constants_modifications (Runtime module namespace reference)
- battle_modifiers_ext.modification_cache — IMPORTS → battle_modifiers_ext.modification_cache.modification_cache (Runtime module namespace reference)
- battle_modifiers_ext.modification_cache — IMPORTS → battle_modifiers_ext.modification_cache.vehicle_modifications (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:48:40Z | runtime_introspection | Read-only REPL inventory: 2 symbols and 3 relationships.
