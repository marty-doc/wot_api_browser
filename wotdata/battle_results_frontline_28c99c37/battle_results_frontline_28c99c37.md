# battle_results.frontline runtime API

- Module: battle_results.frontline
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:49Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### battle_results.frontline

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BATTLE_RESULTS", 
    "ENTRY_TYPE", 
    "ValueReplayPacker", 
    "absolute_import"
  ]
}

### battle_results.frontline.ENTRY_TYPE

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

### battle_results.frontline.ValueReplayPacker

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

### battle_results.frontline.ValueReplayPacker.pack

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_results.frontline.ValueReplayPacker"
}

### battle_results.frontline.ValueReplayPacker.unpack

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_results.frontline.ValueReplayPacker"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- battle_results.frontline.ValueReplayPacker — DECLARES_METHOD → battle_results.frontline.ValueReplayPacker.pack (Runtime class dictionary)
- battle_results.frontline.ValueReplayPacker — DECLARES_METHOD → battle_results.frontline.ValueReplayPacker.unpack (Runtime class dictionary)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:49Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 2 relationships.
