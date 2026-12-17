# post_progression_prices_common runtime API

- Module: post_progression_prices_common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:26Z
- Symbols: 2
- Resources: 0

## Runtime symbols

### post_progression_prices_common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "absolute_import", 
    "getPostProgressionPrice", 
    "vehicles"
  ]
}

### post_progression_prices_common.getPostProgressionPrice

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "priceTag", 
      "vehType", 
      "priceContainer"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/post_progression_prices_common.py", 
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

- post_progression_prices_common — IMPORTS → items.vehicles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:26Z | runtime_introspection | Read-only REPL inventory: 2 symbols and 1 relationships.
