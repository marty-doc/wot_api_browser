# last_stand.gui.scaleform.daapi.view.meta.LSBattleStatisticDataControllerMeta runtime API

- Module: last_stand.gui.scaleform.daapi.view.meta.LSBattleStatisticDataControllerMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:36Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.meta.LSBattleStatisticDataControllerMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ClassicStatisticsDataController", 
    "LSBattleStatisticDataControllerMeta"
  ]
}

### last_stand.gui.scaleform.daapi.view.meta.LSBattleStatisticDataControllerMeta.ClassicStatisticsDataController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_createExchangeBroker", 
    "_createExchangeCollector"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
  ]
}

### last_stand.gui.scaleform.daapi.view.meta.LSBattleStatisticDataControllerMeta.ClassicStatisticsDataController._createExchangeBroker

- Kind: method
- Signature: (self, exchangeCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.LSBattleStatisticDataControllerMeta.ClassicStatisticsDataController"
}

### last_stand.gui.scaleform.daapi.view.meta.LSBattleStatisticDataControllerMeta.ClassicStatisticsDataController._createExchangeCollector

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.LSBattleStatisticDataControllerMeta.ClassicStatisticsDataController"
}

### last_stand.gui.scaleform.daapi.view.meta.LSBattleStatisticDataControllerMeta.LSBattleStatisticDataControllerMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ClassicStatisticsDataController"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.scaleform.daapi.view.meta.LSBattleStatisticDataControllerMeta.ClassicStatisticsDataController — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.LSBattleStatisticDataControllerMeta.ClassicStatisticsDataController._createExchangeBroker (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.LSBattleStatisticDataControllerMeta.ClassicStatisticsDataController — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.LSBattleStatisticDataControllerMeta.ClassicStatisticsDataController._createExchangeCollector (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.LSBattleStatisticDataControllerMeta.ClassicStatisticsDataController — INHERITS → gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.meta.LSBattleStatisticDataControllerMeta.LSBattleStatisticDataControllerMeta — INHERITS → gui.Scaleform.daapi.view.battle.classic.stats_exchange.ClassicStatisticsDataController (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:36Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 4 relationships.
