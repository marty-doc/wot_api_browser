# battle_results.battle_royale runtime API

- Module: battle_results.battle_royale
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:33Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### battle_results.battle_royale

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BATTLE_RESULTS", 
    "ENTRY_TYPE", 
    "MergeDictPacker", 
    "ValueReplayPacker", 
    "absolute_import"
  ]
}

### battle_results.battle_royale.ENTRY_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ACCOUNT_ALL", 
    "ACCOUNT_SELF", 
    "ALL", 
    "COMMON", 
    "PLAYER_INFO", 
    "SERVER", 
    "VEHICLE_ALL", 
    "VEHICLE_SELF"
  ], 
  "bases": []
}

### battle_results.battle_royale.MergeDictPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "merge", 
    "meta", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_results.battle_royale.MergeDictPacker.merge

- Kind: method
- Signature: (self, pack)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_results.battle_royale.MergeDictPacker"
}

### battle_results.battle_royale.MergeDictPacker.meta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_results.battle_royale.MergeDictPacker"
}

### battle_results.battle_royale.MergeDictPacker.pack

- Kind: method
- Signature: (self, dataDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_results.battle_royale.MergeDictPacker"
}

### battle_results.battle_royale.MergeDictPacker.unpack

- Kind: method
- Signature: (self, dataList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_results.battle_royale.MergeDictPacker"
}

### battle_results.battle_royale.ValueReplayPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "pack", 
    "unpack"
  ], 
  "bases": []
}

### battle_results.battle_royale.ValueReplayPacker.pack

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_results.battle_royale.ValueReplayPacker"
}

### battle_results.battle_royale.ValueReplayPacker.unpack

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_results.battle_royale.ValueReplayPacker"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- battle_results.battle_royale.MergeDictPacker — DECLARES_METHOD → battle_results.battle_royale.MergeDictPacker.merge (Runtime class dictionary)
- battle_results.battle_royale.MergeDictPacker — DECLARES_METHOD → battle_results.battle_royale.MergeDictPacker.meta (Runtime class dictionary)
- battle_results.battle_royale.MergeDictPacker — DECLARES_METHOD → battle_results.battle_royale.MergeDictPacker.pack (Runtime class dictionary)
- battle_results.battle_royale.MergeDictPacker — DECLARES_METHOD → battle_results.battle_royale.MergeDictPacker.unpack (Runtime class dictionary)
- battle_results.battle_royale.MergeDictPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_results.battle_royale.ValueReplayPacker — DECLARES_METHOD → battle_results.battle_royale.ValueReplayPacker.pack (Runtime class dictionary)
- battle_results.battle_royale.ValueReplayPacker — DECLARES_METHOD → battle_results.battle_royale.ValueReplayPacker.unpack (Runtime class dictionary)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:49Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 7 relationships.
