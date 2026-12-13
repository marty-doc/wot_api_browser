# exchange runtime API

- Module: exchange
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:26Z
- Symbols: 1
- Resources: 0

## Runtime symbols

### exchange

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "personal_discounts_constants", 
    "personal_discounts_helper", 
    "personal_discounts_parser", 
    "personal_discounts_validator"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- exchange — IMPORTS → exchange.personal_discounts_constants (Runtime module namespace reference)
- exchange — IMPORTS → exchange.personal_discounts_helper (Runtime module namespace reference)
- exchange — IMPORTS → exchange.personal_discounts_parser (Runtime module namespace reference)
- exchange — IMPORTS → exchange.personal_discounts_validator (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:26Z | runtime_introspection | Read-only REPL inventory: 1 symbols and 4 relationships.
