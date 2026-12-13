# gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:51Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BaseMissionDetailsContainerViewMeta", 
    "MissionDetailsContainerViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.BaseMissionDetailsContainerViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "as_setInitDataS", 
    "as_setMissionDataS", 
    "closeView", 
    "requestMissionData"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.BaseMissionDetailsContainerViewMeta.as_setInitDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.BaseMissionDetailsContainerViewMeta"
}

### gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.BaseMissionDetailsContainerViewMeta.as_setMissionDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.BaseMissionDetailsContainerViewMeta"
}

### gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.BaseMissionDetailsContainerViewMeta.closeView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.BaseMissionDetailsContainerViewMeta"
}

### gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.BaseMissionDetailsContainerViewMeta.requestMissionData

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.BaseMissionDetailsContainerViewMeta"
}

### gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.MissionDetailsContainerViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "onTokenBuyClick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BaseMissionDetailsContainerViewMeta.BaseMissionDetailsContainerViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.MissionDetailsContainerViewMeta.onTokenBuyClick

- Kind: method
- Signature: (self, tokenId, questId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.MissionDetailsContainerViewMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.BaseMissionDetailsContainerViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.BaseMissionDetailsContainerViewMeta.as_setInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.BaseMissionDetailsContainerViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.BaseMissionDetailsContainerViewMeta.as_setMissionDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.BaseMissionDetailsContainerViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.BaseMissionDetailsContainerViewMeta.closeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.BaseMissionDetailsContainerViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.BaseMissionDetailsContainerViewMeta.requestMissionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.BaseMissionDetailsContainerViewMeta — INHERITS → gui.Scaleform.framework.entities.View.View (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.MissionDetailsContainerViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.MissionDetailsContainerViewMeta.onTokenBuyClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionDetailsContainerViewMeta.MissionDetailsContainerViewMeta — INHERITS → gui.Scaleform.daapi.view.meta.BaseMissionDetailsContainerViewMeta.BaseMissionDetailsContainerViewMeta (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:51Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 7 relationships.
