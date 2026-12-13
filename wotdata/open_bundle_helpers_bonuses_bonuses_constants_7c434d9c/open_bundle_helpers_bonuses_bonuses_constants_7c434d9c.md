# open_bundle.helpers.bonuses.bonuses_constants runtime API

- Module: open_bundle.helpers.bonuses.bonuses_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:04Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### open_bundle.helpers.bonuses.bonuses_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ATTACHMENTS_TOKEN_NAME", 
    "BonusesLayoutAttrs"
  ]
}

### open_bundle.helpers.bonuses.bonuses_constants.ATTACHMENTS_TOKEN_NAME

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### open_bundle.helpers.bonuses.bonuses_constants.BonusesLayoutAttrs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BONUSES", 
    "DEFAULT", 
    "ID", 
    "MAIN", 
    "OVERRIDE", 
    "PRIORITY", 
    "VISIBILITY"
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

- open_bundle.helpers.bonuses.bonuses_constants.BonusesLayoutAttrs — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:04Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 1 relationships.
