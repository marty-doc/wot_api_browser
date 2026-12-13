# BattleRoyaleConstants runtime API

- Module: BattleRoyaleConstants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:04Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### BattleRoyaleConstants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BATTLE_ROYALE_REPAIR_COST", 
    "CMD_BATTLE_ROYALE_OPERATE_BRCOIN", 
    "CMD_BATTLE_ROYALE_OPERATE_STPCOIN", 
    "CMD_BATTLE_ROYALE_SET_RATING", 
    "Currency", 
    "absolute_import"
  ]
}

### BattleRoyaleConstants.BATTLE_ROYALE_REPAIR_COST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### BattleRoyaleConstants.CMD_BATTLE_ROYALE_OPERATE_BRCOIN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### BattleRoyaleConstants.CMD_BATTLE_ROYALE_OPERATE_STPCOIN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### BattleRoyaleConstants.CMD_BATTLE_ROYALE_SET_RATING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### BattleRoyaleConstants.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BRCOIN", 
    "STPCOIN"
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

- BattleRoyaleConstants.Currency — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:17Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 1 relationships.
