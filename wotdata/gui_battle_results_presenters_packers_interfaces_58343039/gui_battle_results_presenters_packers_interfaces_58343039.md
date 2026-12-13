# gui.battle_results.presenters.packers.interfaces runtime API

- Module: gui.battle_results.presenters.packers.interfaces
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:38Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### gui.battle_results.presenters.packers.interfaces

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "IBattleResultsPacker", 
    "ICurrencyPacker", 
    "IStatisticsPacker", 
    "ITooltipPacker", 
    "typing"
  ]
}

### gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "packModel", 
    "updateModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker.packModel

- Kind: method
- Signature: (cls, model, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker"
}

### gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker.updateModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker"
}

### gui.battle_results.presenters.packers.interfaces.ICurrencyPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "packModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.presenters.packers.interfaces.ICurrencyPacker.packModel

- Kind: method
- Signature: (cls, model, currencyType, battleResults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.interfaces.ICurrencyPacker"
}

### gui.battle_results.presenters.packers.interfaces.IStatisticsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "packModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.presenters.packers.interfaces.IStatisticsPacker.packModel

- Kind: method
- Signature: (cls, model, info, battleResult)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.interfaces.IStatisticsPacker"
}

### gui.battle_results.presenters.packers.interfaces.ITooltipPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "packTooltip"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.presenters.packers.interfaces.ITooltipPacker.packTooltip

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.interfaces.ITooltipPacker"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker.updateModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.packers.interfaces.ICurrencyPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.interfaces.ICurrencyPacker.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.interfaces.ICurrencyPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.packers.interfaces.IStatisticsPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.interfaces.IStatisticsPacker.packModel (Runtime class dictionary)
- gui.battle_results.presenters.packers.interfaces.IStatisticsPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.packers.interfaces.ITooltipPacker — DECLARES_METHOD → gui.battle_results.presenters.packers.interfaces.ITooltipPacker.packTooltip (Runtime class dictionary)
- gui.battle_results.presenters.packers.interfaces.ITooltipPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.presenters.packers.interfaces — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:44:00Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 10 relationships.
