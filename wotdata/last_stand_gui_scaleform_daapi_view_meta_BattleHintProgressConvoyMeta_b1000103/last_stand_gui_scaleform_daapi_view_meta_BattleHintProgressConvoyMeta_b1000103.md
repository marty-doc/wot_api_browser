# last_stand.gui.scaleform.daapi.view.meta.BattleHintProgressConvoyMeta runtime API

- Module: last_stand.gui.scaleform.daapi.view.meta.BattleHintProgressConvoyMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:35Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.meta.BattleHintProgressConvoyMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BattleHintProgressConvoyMeta", 
    "BattleHintProgressDefenceMeta"
  ]
}

### last_stand.gui.scaleform.daapi.view.meta.BattleHintProgressConvoyMeta.BattleHintProgressConvoyMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "as_setConvoyVehiclesStatusS"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.meta.BattleHintProgressDefenceMeta.BattleHintProgressDefenceMeta"
  ]
}

### last_stand.gui.scaleform.daapi.view.meta.BattleHintProgressConvoyMeta.BattleHintProgressConvoyMeta.as_setConvoyVehiclesStatusS

- Kind: method
- Signature: (self, states)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.BattleHintProgressConvoyMeta.BattleHintProgressConvoyMeta"
}

### last_stand.gui.scaleform.daapi.view.meta.BattleHintProgressConvoyMeta.BattleHintProgressDefenceMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "as_handleAsReplayS", 
    "as_updateHealthPointsS", 
    "as_updateProgressS", 
    "as_updateVehiclesS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.meta.BattleHintProgressConvoyMeta.BattleHintProgressDefenceMeta.as_handleAsReplayS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.BattleHintProgressConvoyMeta.BattleHintProgressDefenceMeta"
}

### last_stand.gui.scaleform.daapi.view.meta.BattleHintProgressConvoyMeta.BattleHintProgressDefenceMeta.as_updateHealthPointsS

- Kind: method
- Signature: (self, nextWavePoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.BattleHintProgressConvoyMeta.BattleHintProgressDefenceMeta"
}

### last_stand.gui.scaleform.daapi.view.meta.BattleHintProgressConvoyMeta.BattleHintProgressDefenceMeta.as_updateProgressS

- Kind: method
- Signature: (self, value, progressValue, pointsLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.BattleHintProgressConvoyMeta.BattleHintProgressDefenceMeta"
}

### last_stand.gui.scaleform.daapi.view.meta.BattleHintProgressConvoyMeta.BattleHintProgressDefenceMeta.as_updateVehiclesS

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.BattleHintProgressConvoyMeta.BattleHintProgressDefenceMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.scaleform.daapi.view.meta.BattleHintProgressConvoyMeta.BattleHintProgressConvoyMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.BattleHintProgressConvoyMeta.BattleHintProgressConvoyMeta.as_setConvoyVehiclesStatusS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.BattleHintProgressConvoyMeta.BattleHintProgressConvoyMeta — INHERITS → last_stand.gui.scaleform.daapi.view.meta.BattleHintProgressDefenceMeta.BattleHintProgressDefenceMeta (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.meta.BattleHintProgressConvoyMeta.BattleHintProgressDefenceMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.BattleHintProgressConvoyMeta.BattleHintProgressDefenceMeta.as_handleAsReplayS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.BattleHintProgressConvoyMeta.BattleHintProgressDefenceMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.BattleHintProgressConvoyMeta.BattleHintProgressDefenceMeta.as_updateHealthPointsS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.BattleHintProgressConvoyMeta.BattleHintProgressDefenceMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.BattleHintProgressConvoyMeta.BattleHintProgressDefenceMeta.as_updateProgressS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.BattleHintProgressConvoyMeta.BattleHintProgressDefenceMeta — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.meta.BattleHintProgressConvoyMeta.BattleHintProgressDefenceMeta.as_updateVehiclesS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.BattleHintProgressConvoyMeta.BattleHintProgressDefenceMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:35Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 7 relationships.
