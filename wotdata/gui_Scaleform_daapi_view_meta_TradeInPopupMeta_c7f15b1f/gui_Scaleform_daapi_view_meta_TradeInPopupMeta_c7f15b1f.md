# gui.Scaleform.daapi.view.meta.TradeInPopupMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.TradeInPopupMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:06Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.TradeInPopupMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "SmartPopOverView", 
    "TradeInPopupMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.TradeInPopupMeta.SmartPopOverView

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

### gui.Scaleform.daapi.view.meta.TradeInPopupMeta.TradeInPopupMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "as_getDPS", 
    "as_setInitDataS", 
    "onSelectVehicle"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.meta.TradeInPopupMeta.TradeInPopupMeta.as_getDPS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TradeInPopupMeta.TradeInPopupMeta"
}

### gui.Scaleform.daapi.view.meta.TradeInPopupMeta.TradeInPopupMeta.as_setInitDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TradeInPopupMeta.TradeInPopupMeta"
}

### gui.Scaleform.daapi.view.meta.TradeInPopupMeta.TradeInPopupMeta.onSelectVehicle

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TradeInPopupMeta.TradeInPopupMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.TradeInPopupMeta.SmartPopOverView — INHERITS → gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.TradeInPopupMeta.TradeInPopupMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TradeInPopupMeta.TradeInPopupMeta.as_getDPS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TradeInPopupMeta.TradeInPopupMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TradeInPopupMeta.TradeInPopupMeta.as_setInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TradeInPopupMeta.TradeInPopupMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TradeInPopupMeta.TradeInPopupMeta.onSelectVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TradeInPopupMeta.TradeInPopupMeta — INHERITS → gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:29:06Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 5 relationships.
