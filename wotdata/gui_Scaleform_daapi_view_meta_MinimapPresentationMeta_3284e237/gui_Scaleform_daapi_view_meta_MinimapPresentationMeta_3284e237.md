# gui.Scaleform.daapi.view.meta.MinimapPresentationMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.MinimapPresentationMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:51Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.MinimapPresentationMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "MinimapEntityMeta", 
    "MinimapPresentationMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapEntityMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "as_updatePointsS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapEntityMeta.as_updatePointsS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapEntityMeta"
}

### gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "as_addPoiS", 
    "as_addPointS", 
    "as_changeMapS", 
    "as_clearS", 
    "setMap", 
    "setMinimapData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.MinimapEntityMeta.MinimapEntityMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta.as_addPoiS

- Kind: method
- Signature: (self, x, y, type, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta"
}

### gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta.as_addPointS

- Kind: method
- Signature: (self, x, y, type, color, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta"
}

### gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta.as_changeMapS

- Kind: method
- Signature: (self, texture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta"
}

### gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta.as_clearS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta"
}

### gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta.setMap

- Kind: method
- Signature: (self, arenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta"
}

### gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta.setMinimapData

- Kind: method
- Signature: (self, arenaID, playerTeam, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapEntityMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapEntityMeta.as_updatePointsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapEntityMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta.as_addPoiS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta.as_addPointS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta.as_changeMapS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta.as_clearS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta.setMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta.setMinimapData (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MinimapPresentationMeta.MinimapPresentationMeta — INHERITS → gui.Scaleform.daapi.view.meta.MinimapEntityMeta.MinimapEntityMeta (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:51Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 9 relationships.
