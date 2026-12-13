# gui.Scaleform.daapi.view.meta.PrimeTimeMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.PrimeTimeMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:56Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.PrimeTimeMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "PrimeTimeMeta", 
    "WrapperViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.PrimeTimeMeta.PrimeTimeMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "apply", 
    "as_getServersDPS", 
    "as_setDataS", 
    "closeView", 
    "selectServer"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.WrapperViewMeta.WrapperViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.PrimeTimeMeta.PrimeTimeMeta.apply

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PrimeTimeMeta.PrimeTimeMeta"
}

### gui.Scaleform.daapi.view.meta.PrimeTimeMeta.PrimeTimeMeta.as_getServersDPS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PrimeTimeMeta.PrimeTimeMeta"
}

### gui.Scaleform.daapi.view.meta.PrimeTimeMeta.PrimeTimeMeta.as_setDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PrimeTimeMeta.PrimeTimeMeta"
}

### gui.Scaleform.daapi.view.meta.PrimeTimeMeta.PrimeTimeMeta.closeView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PrimeTimeMeta.PrimeTimeMeta"
}

### gui.Scaleform.daapi.view.meta.PrimeTimeMeta.PrimeTimeMeta.selectServer

- Kind: method
- Signature: (self, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PrimeTimeMeta.PrimeTimeMeta"
}

### gui.Scaleform.daapi.view.meta.PrimeTimeMeta.WrapperViewMeta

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

### gui.Scaleform.daapi.view.meta.PrimeTimeMeta.WrapperViewMeta.as_hideWaitingS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PrimeTimeMeta.WrapperViewMeta"
}

### gui.Scaleform.daapi.view.meta.PrimeTimeMeta.WrapperViewMeta.as_showWaitingS

- Kind: method
- Signature: (self, msg, props)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PrimeTimeMeta.WrapperViewMeta"
}

### gui.Scaleform.daapi.view.meta.PrimeTimeMeta.WrapperViewMeta.onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.PrimeTimeMeta.WrapperViewMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.PrimeTimeMeta.PrimeTimeMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PrimeTimeMeta.PrimeTimeMeta.apply (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PrimeTimeMeta.PrimeTimeMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PrimeTimeMeta.PrimeTimeMeta.as_getServersDPS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PrimeTimeMeta.PrimeTimeMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PrimeTimeMeta.PrimeTimeMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PrimeTimeMeta.PrimeTimeMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PrimeTimeMeta.PrimeTimeMeta.closeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PrimeTimeMeta.PrimeTimeMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PrimeTimeMeta.PrimeTimeMeta.selectServer (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PrimeTimeMeta.PrimeTimeMeta — INHERITS → gui.Scaleform.daapi.view.meta.WrapperViewMeta.WrapperViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.PrimeTimeMeta.WrapperViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PrimeTimeMeta.WrapperViewMeta.as_hideWaitingS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PrimeTimeMeta.WrapperViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PrimeTimeMeta.WrapperViewMeta.as_showWaitingS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PrimeTimeMeta.WrapperViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.PrimeTimeMeta.WrapperViewMeta.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.PrimeTimeMeta.WrapperViewMeta — INHERITS → gui.Scaleform.framework.entities.View.View (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:56Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
