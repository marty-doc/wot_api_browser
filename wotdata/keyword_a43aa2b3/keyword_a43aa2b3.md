# keyword runtime API

- Module: keyword
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:54Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### keyword

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "iskeyword", 
    "kwlist", 
    "main"
  ]
}

### keyword.iskeyword

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

x.__contains__(y) <==> y in x.

Attributes JSON:
{
  "callable": true
}

### keyword.main

- Kind: function
- Signature: ()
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

No relationships recorded yet.

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:54Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 0 relationships.
