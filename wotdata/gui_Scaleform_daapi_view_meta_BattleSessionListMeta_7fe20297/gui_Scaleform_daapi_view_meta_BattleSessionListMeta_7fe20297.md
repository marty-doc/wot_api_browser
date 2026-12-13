# gui.Scaleform.daapi.view.meta.BattleSessionListMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.BattleSessionListMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:37Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.BattleSessionListMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AbstractWindowView", 
    "BattleSessionListMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.BattleSessionListMeta.AbstractWindowView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_populate", 
    "onTryClosing"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.BattleSessionListMeta.AbstractWindowView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionListMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.BattleSessionListMeta.AbstractWindowView.onTryClosing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionListMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.BattleSessionListMeta.BattleSessionListMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "as_refreshListS", 
    "getClientID", 
    "requestToJoinTeam"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.BattleSessionListMeta.BattleSessionListMeta.as_refreshListS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionListMeta.BattleSessionListMeta"
}

### gui.Scaleform.daapi.view.meta.BattleSessionListMeta.BattleSessionListMeta.getClientID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionListMeta.BattleSessionListMeta"
}

### gui.Scaleform.daapi.view.meta.BattleSessionListMeta.BattleSessionListMeta.requestToJoinTeam

- Kind: method
- Signature: (self, prbID, prbType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.BattleSessionListMeta.BattleSessionListMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.BattleSessionListMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionListMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionListMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionListMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionListMeta.AbstractWindowView — INHERITS → gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.BattleSessionListMeta.BattleSessionListMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionListMeta.BattleSessionListMeta.as_refreshListS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionListMeta.BattleSessionListMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionListMeta.BattleSessionListMeta.getClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionListMeta.BattleSessionListMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.BattleSessionListMeta.BattleSessionListMeta.requestToJoinTeam (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.BattleSessionListMeta.BattleSessionListMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:37Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 7 relationships.
