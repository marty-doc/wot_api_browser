# nations runtime API

- Module: nations
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:41Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### nations

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "ALLIANCES_TAGS", 
    "ALLIANCES_TAGS_ORDER", 
    "ALLIANCE_IDS", 
    "ALLIANCE_IDS_MAP", 
    "ALLIANCE_TO_NATIONS", 
    "ALL_NATIONS_INDEX", 
    "AVAILABLE_NAMES", 
    "Alliances", 
    "INDICES", 
    "MAP", 
    "NAMES", 
    "NATION_TO_ALLIANCE_IDS_MAP", 
    "NONE_INDEX"
  ]
}

### nations.ALL_NATIONS_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### nations.Alliances

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "FRANCE", 
    "GERMANY", 
    "USA", 
    "USSR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### nations.NONE_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- nations.Alliances — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:41Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 1 relationships.
