# gui.Scaleform.daapi.view.meta.SplashScreenMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.SplashScreenMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:03Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.SplashScreenMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DAAPISimpleContainerMeta", 
    "SplashScreenMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.SplashScreenMeta.DAAPISimpleContainerMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "as_disposeS", 
    "as_populateS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule"
  ]
}

### gui.Scaleform.daapi.view.meta.SplashScreenMeta.DAAPISimpleContainerMeta.as_disposeS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SplashScreenMeta.DAAPISimpleContainerMeta"
}

### gui.Scaleform.daapi.view.meta.SplashScreenMeta.DAAPISimpleContainerMeta.as_populateS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SplashScreenMeta.DAAPISimpleContainerMeta"
}

### gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "as_fadeOutS", 
    "as_playVideoS", 
    "as_setSizeS", 
    "fadeOutComplete", 
    "onComplete", 
    "onError"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.DAAPISimpleContainerMeta.DAAPISimpleContainerMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta.as_fadeOutS

- Kind: method
- Signature: (self, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta"
}

### gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta.as_playVideoS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta"
}

### gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta.as_setSizeS

- Kind: method
- Signature: (self, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta"
}

### gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta.fadeOutComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta"
}

### gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta.onComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta"
}

### gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta.onError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.SplashScreenMeta.DAAPISimpleContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SplashScreenMeta.DAAPISimpleContainerMeta.as_disposeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SplashScreenMeta.DAAPISimpleContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SplashScreenMeta.DAAPISimpleContainerMeta.as_populateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SplashScreenMeta.DAAPISimpleContainerMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta.as_fadeOutS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta.as_playVideoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta.as_setSizeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta.fadeOutComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta.onComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta.onError (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.SplashScreenMeta.SplashScreenMeta — INHERITS → gui.Scaleform.daapi.view.meta.DAAPISimpleContainerMeta.DAAPISimpleContainerMeta (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:29:03Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
