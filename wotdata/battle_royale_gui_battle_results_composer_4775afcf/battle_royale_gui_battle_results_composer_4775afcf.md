# battle_royale.gui.battle_results.composer runtime API

- Module: battle_royale.gui.battle_results.composer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:52Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### battle_royale.gui.battle_results.composer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BattleRoyaleStatsComposer", 
    "IBattleResultStatsCtrl", 
    "absolute_import", 
    "base", 
    "event_dispatcher", 
    "templates"
  ]
}

### battle_royale.gui.battle_results.composer.BattleRoyaleStatsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "getVO", 
    "onResultsPosted", 
    "onShowResults", 
    "setResults"
  ], 
  "bases": [
    "gui.battle_results.stats_ctrl.IBattleResultStatsCtrl"
  ]
}

### battle_royale.gui.battle_results.composer.BattleRoyaleStatsComposer.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.composer.BattleRoyaleStatsComposer"
}

### battle_royale.gui.battle_results.composer.BattleRoyaleStatsComposer.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.composer.BattleRoyaleStatsComposer"
}

### battle_royale.gui.battle_results.composer.BattleRoyaleStatsComposer.onResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.composer.BattleRoyaleStatsComposer"
}

### battle_royale.gui.battle_results.composer.BattleRoyaleStatsComposer.onShowResults

- Kind: method
- Signature: (arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.composer.BattleRoyaleStatsComposer"
}

### battle_royale.gui.battle_results.composer.BattleRoyaleStatsComposer.setResults

- Kind: method
- Signature: (self, results, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.composer.BattleRoyaleStatsComposer"
}

### battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl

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

### battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl"
}

### battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl.ctrlImplType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl"
}

### battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl.getResults

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl"
}

### battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl"
}

### battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl.onResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl"
}

### battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl.onShowResults

- Kind: method
- Signature: (arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl"
}

### battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl.representativeArenaBonusType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl"
}

### battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl.setResults

- Kind: method
- Signature: (self, results, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- battle_royale.gui.battle_results.composer.BattleRoyaleStatsComposer — DECLARES_METHOD → battle_royale.gui.battle_results.composer.BattleRoyaleStatsComposer.clear (Runtime class dictionary)
- battle_royale.gui.battle_results.composer.BattleRoyaleStatsComposer — DECLARES_METHOD → battle_royale.gui.battle_results.composer.BattleRoyaleStatsComposer.getVO (Runtime class dictionary)
- battle_royale.gui.battle_results.composer.BattleRoyaleStatsComposer — DECLARES_METHOD → battle_royale.gui.battle_results.composer.BattleRoyaleStatsComposer.onResultsPosted (Runtime class dictionary)
- battle_royale.gui.battle_results.composer.BattleRoyaleStatsComposer — DECLARES_METHOD → battle_royale.gui.battle_results.composer.BattleRoyaleStatsComposer.onShowResults (Runtime class dictionary)
- battle_royale.gui.battle_results.composer.BattleRoyaleStatsComposer — DECLARES_METHOD → battle_royale.gui.battle_results.composer.BattleRoyaleStatsComposer.setResults (Runtime class dictionary)
- battle_royale.gui.battle_results.composer.BattleRoyaleStatsComposer — INHERITS → gui.battle_results.stats_ctrl.IBattleResultStatsCtrl (Runtime class __bases__)
- battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl — DECLARES_METHOD → battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl.clear (Runtime class dictionary)
- battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl — DECLARES_METHOD → battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl.getResults (Runtime class dictionary)
- battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl — DECLARES_METHOD → battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl.getVO (Runtime class dictionary)
- battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl — DECLARES_METHOD → battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl.onResultsPosted (Runtime class dictionary)
- battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl — DECLARES_METHOD → battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl.onShowResults (Runtime class dictionary)
- battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl — DECLARES_METHOD → battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl.representativeArenaBonusType (Runtime class dictionary)
- battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl — DECLARES_METHOD → battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl.setResults (Runtime class dictionary)
- battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl — DECLARES_PROPERTY → battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl.ctrlImplType (Runtime property descriptor)
- battle_royale.gui.battle_results.composer.IBattleResultStatsCtrl — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_results.composer — IMPORTS → battle_royale.gui.battle_results.templates (Runtime module namespace reference)
- battle_royale.gui.battle_results.composer — IMPORTS → battle_royale.gui.shared.event_dispatcher (Runtime module namespace reference)
- battle_royale.gui.battle_results.composer — IMPORTS → gui.battle_results.components.base (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:52Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 18 relationships.
