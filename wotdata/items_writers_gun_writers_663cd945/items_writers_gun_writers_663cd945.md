# items.writers.gun_writers runtime API

- Module: items.writers.gun_writers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:58:49Z
- Symbols: 2
- Resources: 0

## Runtime symbols

### items.writers.gun_writers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_xml", 
    "absolute_import", 
    "shared_writers", 
    "writeRecoilEffect"
  ]
}

### items.writers.gun_writers.writeRecoilEffect

- Kind: function
- Signature: (item, section, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "item", 
      "section", 
      "cache"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/gun_writers.py", 
    "first_line": 7, 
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

- items.writers.gun_writers — IMPORTS → items._xml (Runtime module namespace reference)
- items.writers.gun_writers — IMPORTS → items.writers.shared_writers (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:58:49Z | runtime_introspection | Read-only REPL inventory: 2 symbols and 2 relationships.
