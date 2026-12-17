# gui.battle_results.presenters.packers.interfaces runtime API

- Module: gui.battle_results.presenters.packers.interfaces
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:19Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### gui.battle_results.presenters.packers.interfaces

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "attribute_count": 2, 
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
  "owner_class": "gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "model", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/interfaces.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker.updateModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.presenters.packers.interfaces.IBattleResultsPacker", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "model", 
      "battleResults", 
      "ctx", 
      "isFullUpdate"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/interfaces.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.interfaces.ICurrencyPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "gui.battle_results.presenters.packers.interfaces.ICurrencyPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "model", 
      "currencyType", 
      "battleResults"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/interfaces.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.interfaces.IStatisticsPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "gui.battle_results.presenters.packers.interfaces.IStatisticsPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "model", 
      "info", 
      "battleResult"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/interfaces.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_results.presenters.packers.interfaces.ITooltipPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "gui.battle_results.presenters.packers.interfaces.ITooltipPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "model", 
      "battleResults", 
      "ctx"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_results/presenters/packers/interfaces.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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

- 2026-12-17T12:07:19Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 10 relationships.
