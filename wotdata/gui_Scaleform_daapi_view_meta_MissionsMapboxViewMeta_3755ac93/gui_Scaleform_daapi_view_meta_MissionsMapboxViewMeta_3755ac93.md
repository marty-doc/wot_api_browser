# gui.Scaleform.daapi.view.meta.MissionsMapboxViewMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.MissionsMapboxViewMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:52Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.MissionsMapboxViewMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "MissionsMapboxViewMeta", 
    "MissionsViewBaseMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.MissionsMapboxViewMeta.MissionsMapboxViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "as_showViewS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.MissionsViewBaseMeta.MissionsViewBaseMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.MissionsMapboxViewMeta.MissionsMapboxViewMeta.as_showViewS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsMapboxViewMeta.MissionsMapboxViewMeta"
}

### gui.Scaleform.daapi.view.meta.MissionsMapboxViewMeta.MissionsViewBaseMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "as_hideDummyS", 
    "as_setBackgroundS", 
    "as_setWaitingVisibleS", 
    "as_showDummyS", 
    "dummyClicked"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.meta.MissionsMapboxViewMeta.MissionsViewBaseMeta.as_hideDummyS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsMapboxViewMeta.MissionsViewBaseMeta"
}

### gui.Scaleform.daapi.view.meta.MissionsMapboxViewMeta.MissionsViewBaseMeta.as_setBackgroundS

- Kind: method
- Signature: (self, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsMapboxViewMeta.MissionsViewBaseMeta"
}

### gui.Scaleform.daapi.view.meta.MissionsMapboxViewMeta.MissionsViewBaseMeta.as_setWaitingVisibleS

- Kind: method
- Signature: (self, visible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsMapboxViewMeta.MissionsViewBaseMeta"
}

### gui.Scaleform.daapi.view.meta.MissionsMapboxViewMeta.MissionsViewBaseMeta.as_showDummyS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsMapboxViewMeta.MissionsViewBaseMeta"
}

### gui.Scaleform.daapi.view.meta.MissionsMapboxViewMeta.MissionsViewBaseMeta.dummyClicked

- Kind: method
- Signature: (self, clickType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsMapboxViewMeta.MissionsViewBaseMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.MissionsMapboxViewMeta.MissionsMapboxViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionsMapboxViewMeta.MissionsMapboxViewMeta.as_showViewS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsMapboxViewMeta.MissionsMapboxViewMeta — INHERITS → gui.Scaleform.daapi.view.meta.MissionsViewBaseMeta.MissionsViewBaseMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.MissionsMapboxViewMeta.MissionsViewBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionsMapboxViewMeta.MissionsViewBaseMeta.as_hideDummyS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsMapboxViewMeta.MissionsViewBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionsMapboxViewMeta.MissionsViewBaseMeta.as_setBackgroundS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsMapboxViewMeta.MissionsViewBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionsMapboxViewMeta.MissionsViewBaseMeta.as_setWaitingVisibleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsMapboxViewMeta.MissionsViewBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionsMapboxViewMeta.MissionsViewBaseMeta.as_showDummyS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsMapboxViewMeta.MissionsViewBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionsMapboxViewMeta.MissionsViewBaseMeta.dummyClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsMapboxViewMeta.MissionsViewBaseMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:52Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 8 relationships.
