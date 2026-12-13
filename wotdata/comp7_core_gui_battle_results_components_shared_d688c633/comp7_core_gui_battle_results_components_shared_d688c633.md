# comp7_core.gui.battle_results.components.shared runtime API

- Module: comp7_core.gui.battle_results.components.shared
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:16:16Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### comp7_core.gui.battle_results.components.shared

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "Comp7CoreSortingBlock", 
    "STATS_COMP7_SORTING", 
    "SortingBlock", 
    "absolute_import"
  ]
}

### comp7_core.gui.battle_results.components.shared.Comp7CoreSortingBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_results.components.shared.SortingBlock"
  ]
}

### comp7_core.gui.battle_results.components.shared.STATS_COMP7_SORTING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7_core.gui.battle_results.components.shared.SortingBlock

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_SortingBlock__setting", 
    "criteria", 
    "direction", 
    "getVO", 
    "setRecord", 
    "settingKey"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

### comp7_core.gui.battle_results.components.shared.SortingBlock.criteria

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.shared.SortingBlock"
}

### comp7_core.gui.battle_results.components.shared.SortingBlock.direction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "comp7_core.gui.battle_results.components.shared.SortingBlock"
}

### comp7_core.gui.battle_results.components.shared.SortingBlock.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.shared.SortingBlock"
}

### comp7_core.gui.battle_results.components.shared.SortingBlock.setRecord

- Kind: method
- Signature: (self, result, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.gui.battle_results.components.shared.SortingBlock"
}

### comp7_core.gui.battle_results.components.shared.SortingBlock.settingKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.battle_results.components.shared.SortingBlock"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_core.gui.battle_results.components.shared.Comp7CoreSortingBlock — INHERITS → gui.battle_results.components.shared.SortingBlock (Runtime class __bases__)
- comp7_core.gui.battle_results.components.shared.SortingBlock — DECLARES_METHOD → comp7_core.gui.battle_results.components.shared.SortingBlock.getVO (Runtime class dictionary)
- comp7_core.gui.battle_results.components.shared.SortingBlock — DECLARES_METHOD → comp7_core.gui.battle_results.components.shared.SortingBlock.setRecord (Runtime class dictionary)
- comp7_core.gui.battle_results.components.shared.SortingBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.shared.SortingBlock.criteria (Runtime property descriptor)
- comp7_core.gui.battle_results.components.shared.SortingBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.shared.SortingBlock.direction (Runtime property descriptor)
- comp7_core.gui.battle_results.components.shared.SortingBlock — DECLARES_PROPERTY → comp7_core.gui.battle_results.components.shared.SortingBlock.settingKey (Runtime property descriptor)
- comp7_core.gui.battle_results.components.shared.SortingBlock — INHERITS → gui.battle_results.components.base.StatsBlock (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:22Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 7 relationships.
