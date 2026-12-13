# grinch.gui.battle_results.composer runtime API

- Module: grinch.gui.battle_results.composer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:41:56Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### grinch.gui.battle_results.composer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BattleResult", 
    "GrinchBattleStatsComposer", 
    "RegularStatsComposer", 
    "absolute_import", 
    "namedtuple", 
    "showGrinchResultsView"
  ]
}

### grinch.gui.battle_results.composer.BattleResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

BattleResult(results, reusable)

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

### grinch.gui.battle_results.composer.BattleResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_results.composer.BattleResult"
}

### grinch.gui.battle_results.composer.BattleResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new BattleResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_results.composer.BattleResult"
}

### grinch.gui.battle_results.composer.BattleResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new BattleResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_results.composer.BattleResult"
}

### grinch.gui.battle_results.composer.BattleResult.results

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_results.composer.BattleResult"
}

### grinch.gui.battle_results.composer.BattleResult.reusable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.battle_results.composer.BattleResult"
}

### grinch.gui.battle_results.composer.GrinchBattleStatsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getVO", 
    "onResultsPosted", 
    "onShowResults", 
    "setResults"
  ], 
  "bases": [
    "gui.battle_results.composer.RegularStatsComposer"
  ]
}

### grinch.gui.battle_results.composer.GrinchBattleStatsComposer.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_results.composer.GrinchBattleStatsComposer"
}

### grinch.gui.battle_results.composer.GrinchBattleStatsComposer.onResultsPosted

- Kind: method
- Signature: (arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_results.composer.GrinchBattleStatsComposer"
}

### grinch.gui.battle_results.composer.GrinchBattleStatsComposer.onShowResults

- Kind: method
- Signature: (arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_results.composer.GrinchBattleStatsComposer"
}

### grinch.gui.battle_results.composer.GrinchBattleStatsComposer.setResults

- Kind: method
- Signature: (self, results, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_results.composer.GrinchBattleStatsComposer"
}

### grinch.gui.battle_results.composer.RegularStatsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onResultsPosted"
  ], 
  "bases": [
    "gui.battle_results.composer.StatsComposer"
  ]
}

### grinch.gui.battle_results.composer.RegularStatsComposer.onResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.battle_results.composer.RegularStatsComposer"
}

### grinch.gui.battle_results.composer.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch.gui.battle_results.composer.showGrinchResultsView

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

- grinch.gui.battle_results.composer.BattleResult — DECLARES_METHOD → grinch.gui.battle_results.composer.BattleResult._asdict (Runtime class dictionary)
- grinch.gui.battle_results.composer.BattleResult — DECLARES_METHOD → grinch.gui.battle_results.composer.BattleResult._make (Runtime class dictionary)
- grinch.gui.battle_results.composer.BattleResult — DECLARES_METHOD → grinch.gui.battle_results.composer.BattleResult._replace (Runtime class dictionary)
- grinch.gui.battle_results.composer.BattleResult — DECLARES_PROPERTY → grinch.gui.battle_results.composer.BattleResult.results (Runtime property descriptor)
- grinch.gui.battle_results.composer.BattleResult — DECLARES_PROPERTY → grinch.gui.battle_results.composer.BattleResult.reusable (Runtime property descriptor)
- grinch.gui.battle_results.composer.BattleResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- grinch.gui.battle_results.composer.GrinchBattleStatsComposer — DECLARES_METHOD → grinch.gui.battle_results.composer.GrinchBattleStatsComposer.getVO (Runtime class dictionary)
- grinch.gui.battle_results.composer.GrinchBattleStatsComposer — DECLARES_METHOD → grinch.gui.battle_results.composer.GrinchBattleStatsComposer.onResultsPosted (Runtime class dictionary)
- grinch.gui.battle_results.composer.GrinchBattleStatsComposer — DECLARES_METHOD → grinch.gui.battle_results.composer.GrinchBattleStatsComposer.onShowResults (Runtime class dictionary)
- grinch.gui.battle_results.composer.GrinchBattleStatsComposer — DECLARES_METHOD → grinch.gui.battle_results.composer.GrinchBattleStatsComposer.setResults (Runtime class dictionary)
- grinch.gui.battle_results.composer.GrinchBattleStatsComposer — INHERITS → gui.battle_results.composer.RegularStatsComposer (Runtime class __bases__)
- grinch.gui.battle_results.composer.RegularStatsComposer — DECLARES_METHOD → grinch.gui.battle_results.composer.RegularStatsComposer.onResultsPosted (Runtime class dictionary)
- grinch.gui.battle_results.composer.RegularStatsComposer — INHERITS → gui.battle_results.composer.StatsComposer (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:56Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 13 relationships.
