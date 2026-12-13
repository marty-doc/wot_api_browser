# gui.Scaleform.daapi.view.meta.WaitingTransitionMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.WaitingTransitionMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:12Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.WaitingTransitionMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DAAPISimpleContainerMeta", 
    "WaitingTransitionMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.WaitingTransitionMeta.DAAPISimpleContainerMeta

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

### gui.Scaleform.daapi.view.meta.WaitingTransitionMeta.DAAPISimpleContainerMeta.as_disposeS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.WaitingTransitionMeta.DAAPISimpleContainerMeta"
}

### gui.Scaleform.daapi.view.meta.WaitingTransitionMeta.DAAPISimpleContainerMeta.as_populateS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.WaitingTransitionMeta.DAAPISimpleContainerMeta"
}

### gui.Scaleform.daapi.view.meta.WaitingTransitionMeta.WaitingTransitionMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "as_hideBGS", 
    "as_setTransitionTextS", 
    "as_showBGS", 
    "as_updateStageS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.DAAPISimpleContainerMeta.DAAPISimpleContainerMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.WaitingTransitionMeta.WaitingTransitionMeta.as_hideBGS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.WaitingTransitionMeta.WaitingTransitionMeta"
}

### gui.Scaleform.daapi.view.meta.WaitingTransitionMeta.WaitingTransitionMeta.as_setTransitionTextS

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.WaitingTransitionMeta.WaitingTransitionMeta"
}

### gui.Scaleform.daapi.view.meta.WaitingTransitionMeta.WaitingTransitionMeta.as_showBGS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.WaitingTransitionMeta.WaitingTransitionMeta"
}

### gui.Scaleform.daapi.view.meta.WaitingTransitionMeta.WaitingTransitionMeta.as_updateStageS

- Kind: method
- Signature: (self, width, height, scale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.WaitingTransitionMeta.WaitingTransitionMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.WaitingTransitionMeta.DAAPISimpleContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.WaitingTransitionMeta.DAAPISimpleContainerMeta.as_disposeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.WaitingTransitionMeta.DAAPISimpleContainerMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.WaitingTransitionMeta.DAAPISimpleContainerMeta.as_populateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.WaitingTransitionMeta.DAAPISimpleContainerMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.WaitingTransitionMeta.WaitingTransitionMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.WaitingTransitionMeta.WaitingTransitionMeta.as_hideBGS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.WaitingTransitionMeta.WaitingTransitionMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.WaitingTransitionMeta.WaitingTransitionMeta.as_setTransitionTextS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.WaitingTransitionMeta.WaitingTransitionMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.WaitingTransitionMeta.WaitingTransitionMeta.as_showBGS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.WaitingTransitionMeta.WaitingTransitionMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.WaitingTransitionMeta.WaitingTransitionMeta.as_updateStageS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.WaitingTransitionMeta.WaitingTransitionMeta — INHERITS → gui.Scaleform.daapi.view.meta.DAAPISimpleContainerMeta.DAAPISimpleContainerMeta (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:29:12Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 8 relationships.
