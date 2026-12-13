# lootboxes_common runtime API

- Module: lootboxes_common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:49Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### lootboxes_common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "LOOTBOX_TOKEN_PREFIX", 
    "REROLL_STOP_TOKEN_PREFIX", 
    "SoftException", 
    "absolute_import", 
    "isLootboxToken", 
    "makeLootboxID", 
    "makeLootboxTokenID", 
    "makeStopRerollTokenID"
  ]
}

### lootboxes_common.LOOTBOX_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### lootboxes_common.REROLL_STOP_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### lootboxes_common.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### lootboxes_common.isLootboxToken

- Kind: function
- Signature: (tokenName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### lootboxes_common.makeLootboxID

- Kind: function
- Signature: (tokenName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### lootboxes_common.makeLootboxTokenID

- Kind: function
- Signature: (boxID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### lootboxes_common.makeStopRerollTokenID

- Kind: function
- Signature: (boxID)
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

- lootboxes_common.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:49Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 1 relationships.
