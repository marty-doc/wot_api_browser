# gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:52Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "MissionsTokenPopoverMeta", 
    "SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "as_setListDataProviderS", 
    "as_setStaticDataS", 
    "onBuyBtnClick", 
    "onQuestClick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta.as_setListDataProviderS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta.as_setStaticDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta.onBuyBtnClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta.onQuestClick

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.SmartPopOverView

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

- gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta.as_setListDataProviderS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta.as_setStaticDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta.onBuyBtnClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta.onQuestClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta — INHERITS → gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.SmartPopOverView — INHERITS → gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:52Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.
