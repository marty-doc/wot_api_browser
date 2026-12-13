# gui.Scaleform.daapi.view.meta.WindowViewMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.WindowViewMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:12Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.WindowViewMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "WindowViewMeta", 
    "WrapperViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "as_getGeometryS", 
    "as_setGeometryS", 
    "onSourceLoaded", 
    "onTryClosing", 
    "onWindowMinimize"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.WrapperViewMeta.WrapperViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta.as_getGeometryS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta"
}

### gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta.as_setGeometryS

- Kind: method
- Signature: (self, x, y, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta"
}

### gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta.onSourceLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta"
}

### gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta.onTryClosing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta"
}

### gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta.onWindowMinimize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta"
}

### gui.Scaleform.daapi.view.meta.WindowViewMeta.WrapperViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "as_hideWaitingS", 
    "as_showWaitingS", 
    "onWindowClose"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.View.View"
  ]
}

### gui.Scaleform.daapi.view.meta.WindowViewMeta.WrapperViewMeta.as_hideWaitingS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.WindowViewMeta.WrapperViewMeta"
}

### gui.Scaleform.daapi.view.meta.WindowViewMeta.WrapperViewMeta.as_showWaitingS

- Kind: method
- Signature: (self, msg, props)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.WindowViewMeta.WrapperViewMeta"
}

### gui.Scaleform.daapi.view.meta.WindowViewMeta.WrapperViewMeta.onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.WindowViewMeta.WrapperViewMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta.as_getGeometryS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta.as_setGeometryS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta.onSourceLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta.onWindowMinimize (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta — INHERITS → gui.Scaleform.daapi.view.meta.WrapperViewMeta.WrapperViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.WindowViewMeta.WrapperViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.WindowViewMeta.WrapperViewMeta.as_hideWaitingS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.WindowViewMeta.WrapperViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.WindowViewMeta.WrapperViewMeta.as_showWaitingS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.WindowViewMeta.WrapperViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.WindowViewMeta.WrapperViewMeta.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.WindowViewMeta.WrapperViewMeta — INHERITS → gui.Scaleform.framework.entities.View.View (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:29:12Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
