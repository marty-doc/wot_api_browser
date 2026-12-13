# gui.Scaleform.daapi.view.meta.PopOverViewMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.PopOverViewMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:55Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.PopOverViewMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "PopOverViewMeta", 
    "WrapperViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.PopOverViewMeta.PopOverViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setArrowDirectionS", 
    "as_setArrowPositionS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.WrapperViewMeta.WrapperViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.PopOverViewMeta.PopOverViewMeta.as_setArrowDirectionS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PopOverViewMeta.PopOverViewMeta"
}

### gui.Scaleform.daapi.view.meta.PopOverViewMeta.PopOverViewMeta.as_setArrowPositionS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PopOverViewMeta.PopOverViewMeta"
}

### gui.Scaleform.daapi.view.meta.PopOverViewMeta.WrapperViewMeta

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

### gui.Scaleform.daapi.view.meta.PopOverViewMeta.WrapperViewMeta.as_hideWaitingS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PopOverViewMeta.WrapperViewMeta"
}

### gui.Scaleform.daapi.view.meta.PopOverViewMeta.WrapperViewMeta.as_showWaitingS

- Kind: method
- Signature: (self, msg, props)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PopOverViewMeta.WrapperViewMeta"
}

### gui.Scaleform.daapi.view.meta.PopOverViewMeta.WrapperViewMeta.onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PopOverViewMeta.WrapperViewMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.PopOverViewMeta.PopOverViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PopOverViewMeta.PopOverViewMeta.as_setArrowDirectionS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PopOverViewMeta.PopOverViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PopOverViewMeta.PopOverViewMeta.as_setArrowPositionS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PopOverViewMeta.PopOverViewMeta — INHERITS → gui.Scaleform.daapi.view.meta.WrapperViewMeta.WrapperViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.PopOverViewMeta.WrapperViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PopOverViewMeta.WrapperViewMeta.as_hideWaitingS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PopOverViewMeta.WrapperViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PopOverViewMeta.WrapperViewMeta.as_showWaitingS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PopOverViewMeta.WrapperViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PopOverViewMeta.WrapperViewMeta.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PopOverViewMeta.WrapperViewMeta — INHERITS → gui.Scaleform.framework.entities.View.View (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:55Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 7 relationships.
