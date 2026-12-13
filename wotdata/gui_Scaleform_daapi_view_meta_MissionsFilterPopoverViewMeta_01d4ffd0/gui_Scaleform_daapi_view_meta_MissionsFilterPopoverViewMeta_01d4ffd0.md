# gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:52Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "MissionsFilterPopoverViewMeta", 
    "SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.MissionsFilterPopoverViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "as_enableDefaultBtnS", 
    "as_setInitDataS", 
    "as_setStateS", 
    "changeFilter", 
    "setDefaultFilter"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.MissionsFilterPopoverViewMeta.as_enableDefaultBtnS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.MissionsFilterPopoverViewMeta"
}

### gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.MissionsFilterPopoverViewMeta.as_setInitDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.MissionsFilterPopoverViewMeta"
}

### gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.MissionsFilterPopoverViewMeta.as_setStateS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.MissionsFilterPopoverViewMeta"
}

### gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.MissionsFilterPopoverViewMeta.changeFilter

- Kind: method
- Signature: (self, hideUnavailable, hideDone)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.MissionsFilterPopoverViewMeta"
}

### gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.MissionsFilterPopoverViewMeta.setDefaultFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.MissionsFilterPopoverViewMeta"
}

### gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.SmartPopOverView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.MissionsFilterPopoverViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.MissionsFilterPopoverViewMeta.as_enableDefaultBtnS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.MissionsFilterPopoverViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.MissionsFilterPopoverViewMeta.as_setInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.MissionsFilterPopoverViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.MissionsFilterPopoverViewMeta.as_setStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.MissionsFilterPopoverViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.MissionsFilterPopoverViewMeta.changeFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.MissionsFilterPopoverViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.MissionsFilterPopoverViewMeta.setDefaultFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.MissionsFilterPopoverViewMeta — INHERITS → gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.MissionsFilterPopoverViewMeta.SmartPopOverView — INHERITS → gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:52Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 7 relationships.
