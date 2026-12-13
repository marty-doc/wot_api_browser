# gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:52Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "MissionsListViewBaseMeta", 
    "MissionsViewBaseMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsListViewBaseMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "as_getDPS", 
    "as_scrollToItemS", 
    "openMissionDetailsView"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.MissionsViewBaseMeta.MissionsViewBaseMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsListViewBaseMeta.as_getDPS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsListViewBaseMeta"
}

### gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsListViewBaseMeta.as_scrollToItemS

- Kind: method
- Signature: (self, idFieldName, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsListViewBaseMeta"
}

### gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsListViewBaseMeta.openMissionDetailsView

- Kind: method
- Signature: (self, id, blockId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsListViewBaseMeta"
}

### gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsViewBaseMeta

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

### gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsViewBaseMeta.as_hideDummyS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsViewBaseMeta"
}

### gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsViewBaseMeta.as_setBackgroundS

- Kind: method
- Signature: (self, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsViewBaseMeta"
}

### gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsViewBaseMeta.as_setWaitingVisibleS

- Kind: method
- Signature: (self, visible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsViewBaseMeta"
}

### gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsViewBaseMeta.as_showDummyS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsViewBaseMeta"
}

### gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsViewBaseMeta.dummyClicked

- Kind: method
- Signature: (self, clickType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsViewBaseMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsListViewBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsListViewBaseMeta.as_getDPS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsListViewBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsListViewBaseMeta.as_scrollToItemS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsListViewBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsListViewBaseMeta.openMissionDetailsView (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsListViewBaseMeta — INHERITS → gui.Scaleform.daapi.view.meta.MissionsViewBaseMeta.MissionsViewBaseMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsViewBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsViewBaseMeta.as_hideDummyS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsViewBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsViewBaseMeta.as_setBackgroundS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsViewBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsViewBaseMeta.as_setWaitingVisibleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsViewBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsViewBaseMeta.as_showDummyS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsViewBaseMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsViewBaseMeta.dummyClicked (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsListViewBaseMeta.MissionsViewBaseMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:52Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
