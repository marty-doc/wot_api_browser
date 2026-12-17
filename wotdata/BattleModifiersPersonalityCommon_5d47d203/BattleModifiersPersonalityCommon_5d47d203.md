# BattleModifiersPersonalityCommon runtime API

- Module: BattleModifiersPersonalityCommon
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:46Z
- Symbols: 2
- Resources: 0

## Runtime symbols

### BattleModifiersPersonalityCommon

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "absolute_import", 
    "battle_modifiers_ext", 
    "extension_rules", 
    "preInit"
  ]
}

### BattleModifiersPersonalityCommon.preInit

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
    "filename": "battle_modifiers/scripts/common/BattleModifiersPersonalityCommon.py", 
    "first_line": 8, 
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

- BattleModifiersPersonalityCommon — IMPORTS → battle_modifiers_ext (Runtime module namespace reference)
- BattleModifiersPersonalityCommon — IMPORTS → extension_rules (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:50:46Z | runtime_introspection | Read-only REPL inventory: 2 symbols and 2 relationships.
