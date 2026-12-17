# battle_modifiers_ext runtime API

- Module: battle_modifiers_ext
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:48:35Z
- Symbols: 2
- Resources: 0

## Runtime symbols

### battle_modifiers_ext

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "absolute_import", 
    "battle_modifier", 
    "battle_modifiers", 
    "battle_params", 
    "constants_ext", 
    "init", 
    "modification_cache", 
    "remapping", 
    "remappings_cache"
  ]
}

### battle_modifiers_ext.init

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
    "filename": "battle_modifiers/scripts/common/battle_modifiers_ext/__init__.py", 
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

- battle_modifiers_ext — IMPORTS → battle_modifiers_ext.battle_modifier (Runtime module namespace reference)
- battle_modifiers_ext — IMPORTS → battle_modifiers_ext.battle_modifiers (Runtime module namespace reference)
- battle_modifiers_ext — IMPORTS → battle_modifiers_ext.battle_params (Runtime module namespace reference)
- battle_modifiers_ext — IMPORTS → battle_modifiers_ext.constants_ext (Runtime module namespace reference)
- battle_modifiers_ext — IMPORTS → battle_modifiers_ext.modification_cache (Runtime module namespace reference)
- battle_modifiers_ext — IMPORTS → battle_modifiers_ext.remapping (Runtime module namespace reference)
- battle_modifiers_ext — IMPORTS → battle_modifiers_ext.remappings_cache (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:48:35Z | runtime_introspection | Read-only REPL inventory: 2 symbols and 7 relationships.
