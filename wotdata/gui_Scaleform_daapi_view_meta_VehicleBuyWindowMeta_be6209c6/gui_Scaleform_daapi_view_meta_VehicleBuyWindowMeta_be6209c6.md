# gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:08Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AbstractWindowView", 
    "VehicleBuyWindowMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.AbstractWindowView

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

### gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.AbstractWindowView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.AbstractWindowView.onTryClosing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.AbstractWindowView"
}

### gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "as_setCreditsS", 
    "as_setGoldS", 
    "as_setInitDataS", 
    "as_setStateS", 
    "as_setTradeInWarningMessagegeS", 
    "as_updateTradeOffVehicleS", 
    "onTradeInClearVehicle", 
    "selectTab", 
    "stateChange", 
    "submit"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta.as_setCreditsS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta"
}

### gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta.as_setGoldS

- Kind: method
- Signature: (self, gold)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta"
}

### gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta.as_setInitDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta"
}

### gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta.as_setStateS

- Kind: method
- Signature: (self, academyEnabled, schoolEnabled, freeEnabled, submitEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta"
}

### gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta.as_setTradeInWarningMessagegeS

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta"
}

### gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta.as_updateTradeOffVehicleS

- Kind: method
- Signature: (self, vehicleBuyTradeOffVo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta"
}

### gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta.onTradeInClearVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta"
}

### gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta.selectTab

- Kind: method
- Signature: (self, tabIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta"
}

### gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta.stateChange

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta"
}

### gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta.submit

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.AbstractWindowView — INHERITS → gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta.as_setCreditsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta.as_setGoldS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta.as_setInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta.as_setStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta.as_setTradeInWarningMessagegeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta.as_updateTradeOffVehicleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta.onTradeInClearVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta.selectTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta.stateChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta.submit (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:29:08Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 14 relationships.
