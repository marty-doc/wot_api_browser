# holiday_ops_common.optional_bonuses runtime API

- Module: holiday_ops_common.optional_bonuses
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:32Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### holiday_ops_common.optional_bonuses

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "CurrentHOConstants", 
    "absolute_import", 
    "isToyBonusExists", 
    "isToyBonusesInSameGroupAlreadyPicked", 
    "mergeToys", 
    "updateBonusesInSameGroup", 
    "updateToyBonusCache", 
    "viewitems", 
    "viewvalues"
  ]
}

### holiday_ops_common.optional_bonuses.CurrentHOConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ARCHIVE_PDATA_KEY", 
    "ARCHIVE_YEAR_KEY", 
    "PDATA_KEY", 
    "TOYS", 
    "TOY_BONUS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops_common.optional_bonuses.isToyBonusExists

- Kind: function
- Signature: (bonusNode, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops_common.optional_bonuses.isToyBonusesInSameGroupAlreadyPicked

- Kind: function
- Signature: (bonusNode, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops_common.optional_bonuses.mergeToys

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops_common.optional_bonuses.updateBonusesInSameGroup

- Kind: function
- Signature: (bonusNode, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops_common.optional_bonuses.updateToyBonusCache

- Kind: function
- Signature: (bonusNode, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops_common.optional_bonuses.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops_common.optional_bonuses.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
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

- holiday_ops_common.optional_bonuses.CurrentHOConstants — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:32Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 1 relationships.
