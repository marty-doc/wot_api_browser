# last_stand.gui.battle_results.composer runtime API

- Module: last_stand.gui.battle_results.composer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:00Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### last_stand.gui.battle_results.composer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BigWorld", 
    "IBattleResultStatsCtrl", 
    "LastStandBattleStatsComposer", 
    "NotificationPriorityLevel", 
    "R", 
    "SystemMessages", 
    "absolute_import", 
    "backport", 
    "event_dispatcher", 
    "prbEntityProperty", 
    "showErrorMessage", 
    "templates"
  ]
}

### last_stand.gui.battle_results.composer.IBattleResultStatsCtrl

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

### last_stand.gui.battle_results.composer.IBattleResultStatsCtrl.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_results.composer.IBattleResultStatsCtrl"
}

### last_stand.gui.battle_results.composer.IBattleResultStatsCtrl.ctrlImplType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_results.composer.IBattleResultStatsCtrl"
}

### last_stand.gui.battle_results.composer.IBattleResultStatsCtrl.getResults

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_results.composer.IBattleResultStatsCtrl"
}

### last_stand.gui.battle_results.composer.IBattleResultStatsCtrl.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_results.composer.IBattleResultStatsCtrl"
}

### last_stand.gui.battle_results.composer.IBattleResultStatsCtrl.onResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_results.composer.IBattleResultStatsCtrl"
}

### last_stand.gui.battle_results.composer.IBattleResultStatsCtrl.onShowResults

- Kind: method
- Signature: (arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_results.composer.IBattleResultStatsCtrl"
}

### last_stand.gui.battle_results.composer.IBattleResultStatsCtrl.representativeArenaBonusType

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_results.composer.IBattleResultStatsCtrl"
}

### last_stand.gui.battle_results.composer.IBattleResultStatsCtrl.setResults

- Kind: method
- Signature: (self, results, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_results.composer.IBattleResultStatsCtrl"
}

### last_stand.gui.battle_results.composer.LastStandBattleStatsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "clear", 
    "getVO", 
    "onResultsPosted", 
    "onShowResults", 
    "popAnimation", 
    "prbEntity", 
    "setResults"
  ], 
  "bases": [
    "gui.battle_results.stats_ctrl.IBattleResultStatsCtrl"
  ]
}

### last_stand.gui.battle_results.composer.LastStandBattleStatsComposer.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_results.composer.LastStandBattleStatsComposer"
}

### last_stand.gui.battle_results.composer.LastStandBattleStatsComposer.getVO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_results.composer.LastStandBattleStatsComposer"
}

### last_stand.gui.battle_results.composer.LastStandBattleStatsComposer.onResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_results.composer.LastStandBattleStatsComposer"
}

### last_stand.gui.battle_results.composer.LastStandBattleStatsComposer.onShowResults

- Kind: method
- Signature: (arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_results.composer.LastStandBattleStatsComposer"
}

### last_stand.gui.battle_results.composer.LastStandBattleStatsComposer.popAnimation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_results.composer.LastStandBattleStatsComposer"
}

### last_stand.gui.battle_results.composer.LastStandBattleStatsComposer.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_results.composer.LastStandBattleStatsComposer"
}

### last_stand.gui.battle_results.composer.LastStandBattleStatsComposer.setResults

- Kind: method
- Signature: (self, results, reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_results.composer.LastStandBattleStatsComposer"
}

### last_stand.gui.battle_results.composer.NotificationPriorityLevel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.battle_results.composer.NotificationPriorityLevel.convertFromNC

- Kind: method
- Signature: (cls, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.battle_results.composer.NotificationPriorityLevel"
}

### last_stand.gui.battle_results.composer.prbEntityProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### last_stand.gui.battle_results.composer.showErrorMessage

- Kind: function
- Signature: ()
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

- last_stand.gui.battle_results.composer.IBattleResultStatsCtrl — DECLARES_METHOD → last_stand.gui.battle_results.composer.IBattleResultStatsCtrl.clear (Runtime class dictionary)
- last_stand.gui.battle_results.composer.IBattleResultStatsCtrl — DECLARES_METHOD → last_stand.gui.battle_results.composer.IBattleResultStatsCtrl.getResults (Runtime class dictionary)
- last_stand.gui.battle_results.composer.IBattleResultStatsCtrl — DECLARES_METHOD → last_stand.gui.battle_results.composer.IBattleResultStatsCtrl.getVO (Runtime class dictionary)
- last_stand.gui.battle_results.composer.IBattleResultStatsCtrl — DECLARES_METHOD → last_stand.gui.battle_results.composer.IBattleResultStatsCtrl.onResultsPosted (Runtime class dictionary)
- last_stand.gui.battle_results.composer.IBattleResultStatsCtrl — DECLARES_METHOD → last_stand.gui.battle_results.composer.IBattleResultStatsCtrl.onShowResults (Runtime class dictionary)
- last_stand.gui.battle_results.composer.IBattleResultStatsCtrl — DECLARES_METHOD → last_stand.gui.battle_results.composer.IBattleResultStatsCtrl.representativeArenaBonusType (Runtime class dictionary)
- last_stand.gui.battle_results.composer.IBattleResultStatsCtrl — DECLARES_METHOD → last_stand.gui.battle_results.composer.IBattleResultStatsCtrl.setResults (Runtime class dictionary)
- last_stand.gui.battle_results.composer.IBattleResultStatsCtrl — DECLARES_PROPERTY → last_stand.gui.battle_results.composer.IBattleResultStatsCtrl.ctrlImplType (Runtime property descriptor)
- last_stand.gui.battle_results.composer.IBattleResultStatsCtrl — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.battle_results.composer.LastStandBattleStatsComposer — DECLARES_METHOD → last_stand.gui.battle_results.composer.LastStandBattleStatsComposer.clear (Runtime class dictionary)
- last_stand.gui.battle_results.composer.LastStandBattleStatsComposer — DECLARES_METHOD → last_stand.gui.battle_results.composer.LastStandBattleStatsComposer.getVO (Runtime class dictionary)
- last_stand.gui.battle_results.composer.LastStandBattleStatsComposer — DECLARES_METHOD → last_stand.gui.battle_results.composer.LastStandBattleStatsComposer.onResultsPosted (Runtime class dictionary)
- last_stand.gui.battle_results.composer.LastStandBattleStatsComposer — DECLARES_METHOD → last_stand.gui.battle_results.composer.LastStandBattleStatsComposer.onShowResults (Runtime class dictionary)
- last_stand.gui.battle_results.composer.LastStandBattleStatsComposer — DECLARES_METHOD → last_stand.gui.battle_results.composer.LastStandBattleStatsComposer.popAnimation (Runtime class dictionary)
- last_stand.gui.battle_results.composer.LastStandBattleStatsComposer — DECLARES_METHOD → last_stand.gui.battle_results.composer.LastStandBattleStatsComposer.setResults (Runtime class dictionary)
- last_stand.gui.battle_results.composer.LastStandBattleStatsComposer — DECLARES_PROPERTY → last_stand.gui.battle_results.composer.LastStandBattleStatsComposer.prbEntity (Runtime property descriptor)
- last_stand.gui.battle_results.composer.LastStandBattleStatsComposer — INHERITS → gui.battle_results.stats_ctrl.IBattleResultStatsCtrl (Runtime class __bases__)
- last_stand.gui.battle_results.composer.NotificationPriorityLevel — DECLARES_METHOD → last_stand.gui.battle_results.composer.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- last_stand.gui.battle_results.composer.NotificationPriorityLevel — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.battle_results.composer.prbEntityProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- last_stand.gui.battle_results.composer — IMPORTS → BigWorld (Runtime module namespace reference)
- last_stand.gui.battle_results.composer — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- last_stand.gui.battle_results.composer — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.battle_results.composer — IMPORTS → last_stand.gui.battle_results.templates (Runtime module namespace reference)
- last_stand.gui.battle_results.composer — IMPORTS → last_stand.gui.shared.event_dispatcher (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:00Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 25 relationships.
