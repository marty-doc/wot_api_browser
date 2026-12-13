# frontline.gui.battle_results.frontline_stats_controller runtime API

- Module: frontline.gui.battle_results.frontline_stats_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:35Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### frontline.gui.battle_results.frontline_stats_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BattleResults", 
    "FrontlineBattleResultStatsCtrl", 
    "IBattleResultStatsCtrl", 
    "SoftException", 
    "absolute_import", 
    "pushNoBattleResultsDataMessage", 
    "showFrontlinePostBattleResultsWindow", 
    "typing"
  ]
}

### frontline.gui.battle_results.frontline_stats_controller.BattleResults

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

BattleResults(results, reusable)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "results", 
    "reusable"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### frontline.gui.battle_results.frontline_stats_controller.BattleResults._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_results.frontline_stats_controller.BattleResults"
}

### frontline.gui.battle_results.frontline_stats_controller.BattleResults._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new BattleResults object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_results.frontline_stats_controller.BattleResults"
}

### frontline.gui.battle_results.frontline_stats_controller.BattleResults._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new BattleResults object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_results.frontline_stats_controller.BattleResults"
}

### frontline.gui.battle_results.frontline_stats_controller.BattleResults.results

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_results.frontline_stats_controller.BattleResults"
}

### frontline.gui.battle_results.frontline_stats_controller.BattleResults.reusable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_results.frontline_stats_controller.BattleResults"
}

### frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "clear", 
    "ctrlImplType", 
    "getResults", 
    "getVO", 
    "onResultsPosted", 
    "onShowResults", 
    "setResults"
  ], 
  "bases": [
    "gui.battle_results.stats_ctrl.IBattleResultStatsCtrl"
  ]
}

### frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl"
}

### frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl.ctrlImplType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl"
}

### frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl.getResults

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl"
}

### frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl"
}

### frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl.onResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl"
}

### frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl.onShowResults

- Kind: method
- Signature: (arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl"
}

### frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl.setResults

- Kind: method
- Signature: (self, results, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl"
}

### frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "CTRL_IMPL_TYPE_FLASH", 
    "CTRL_IMPL_TYPE_GAMEFACE", 
    "clear", 
    "ctrlImplType", 
    "getResults", 
    "getVO", 
    "onResultsPosted", 
    "onShowResults", 
    "representativeArenaBonusType", 
    "setResults"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl"
}

### frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl.ctrlImplType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl"
}

### frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl.getResults

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl"
}

### frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl"
}

### frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl.onResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl"
}

### frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl.onShowResults

- Kind: method
- Signature: (arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl"
}

### frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl.representativeArenaBonusType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl"
}

### frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl.setResults

- Kind: method
- Signature: (self, results, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl"
}

### frontline.gui.battle_results.frontline_stats_controller.SoftException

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

### frontline.gui.battle_results.frontline_stats_controller.pushNoBattleResultsDataMessage

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### frontline.gui.battle_results.frontline_stats_controller.showFrontlinePostBattleResultsWindow

- Kind: function
- Signature: (arenaUniqueID)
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

- frontline.gui.battle_results.frontline_stats_controller.BattleResults — DECLARES_METHOD → frontline.gui.battle_results.frontline_stats_controller.BattleResults._asdict (Runtime class dictionary)
- frontline.gui.battle_results.frontline_stats_controller.BattleResults — DECLARES_METHOD → frontline.gui.battle_results.frontline_stats_controller.BattleResults._make (Runtime class dictionary)
- frontline.gui.battle_results.frontline_stats_controller.BattleResults — DECLARES_METHOD → frontline.gui.battle_results.frontline_stats_controller.BattleResults._replace (Runtime class dictionary)
- frontline.gui.battle_results.frontline_stats_controller.BattleResults — DECLARES_PROPERTY → frontline.gui.battle_results.frontline_stats_controller.BattleResults.results (Runtime property descriptor)
- frontline.gui.battle_results.frontline_stats_controller.BattleResults — DECLARES_PROPERTY → frontline.gui.battle_results.frontline_stats_controller.BattleResults.reusable (Runtime property descriptor)
- frontline.gui.battle_results.frontline_stats_controller.BattleResults — INHERITS → __builtin__.tuple (Runtime class __bases__)
- frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl — DECLARES_METHOD → frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl.clear (Runtime class dictionary)
- frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl — DECLARES_METHOD → frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl.getResults (Runtime class dictionary)
- frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl — DECLARES_METHOD → frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl.getVO (Runtime class dictionary)
- frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl — DECLARES_METHOD → frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl.onResultsPosted (Runtime class dictionary)
- frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl — DECLARES_METHOD → frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl.onShowResults (Runtime class dictionary)
- frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl — DECLARES_METHOD → frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl.setResults (Runtime class dictionary)
- frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl — DECLARES_PROPERTY → frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl.ctrlImplType (Runtime property descriptor)
- frontline.gui.battle_results.frontline_stats_controller.FrontlineBattleResultStatsCtrl — INHERITS → gui.battle_results.stats_ctrl.IBattleResultStatsCtrl (Runtime class __bases__)
- frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl — DECLARES_METHOD → frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl.clear (Runtime class dictionary)
- frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl — DECLARES_METHOD → frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl.getResults (Runtime class dictionary)
- frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl — DECLARES_METHOD → frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl.getVO (Runtime class dictionary)
- frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl — DECLARES_METHOD → frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl.onResultsPosted (Runtime class dictionary)
- frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl — DECLARES_METHOD → frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl.onShowResults (Runtime class dictionary)
- frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl — DECLARES_METHOD → frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl.representativeArenaBonusType (Runtime class dictionary)
- frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl — DECLARES_METHOD → frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl.setResults (Runtime class dictionary)
- frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl — DECLARES_PROPERTY → frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl.ctrlImplType (Runtime property descriptor)
- frontline.gui.battle_results.frontline_stats_controller.IBattleResultStatsCtrl — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.gui.battle_results.frontline_stats_controller.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- frontline.gui.battle_results.frontline_stats_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:35Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 25 relationships.
