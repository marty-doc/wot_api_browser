# gui.ranked_battles.ranked_builders.unreachable_vos runtime API

- Module: gui.ranked_battles.ranked_builders.unreachable_vos
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:28:21Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### gui.ranked_battles.ranked_builders.unreachable_vos

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "R", 
    "backport", 
    "getRankedMainSeasonOnHeader", 
    "getUnreachableVO", 
    "int2roman", 
    "text_styles"
  ]
}

### gui.ranked_battles.ranked_builders.unreachable_vos.getRankedMainSeasonOnHeader

- Kind: function
- Signature: (season, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "season", 
      "itemID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_builders/main_page_vos.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.unreachable_vos.getUnreachableVO

- Kind: function
- Signature: (season, minLevel, maxLevel, isAvailableForBuy, isAvailableForRestore)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "season", 
      "minLevel", 
      "maxLevel", 
      "isAvailableForBuy", 
      "isAvailableForRestore"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/ranked_battles/ranked_builders/unreachable_vos.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.ranked_battles.ranked_builders.unreachable_vos.int2roman

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "number"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 105, 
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

- gui.ranked_battles.ranked_builders.unreachable_vos — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.ranked_battles.ranked_builders.unreachable_vos — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:28:21Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 2 relationships.
