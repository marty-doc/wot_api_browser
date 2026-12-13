# gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:06Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "SmartPopOverView", 
    "TankCarouselFilterPopoverMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.SmartPopOverView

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

### gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "as_setInitDataS", 
    "as_setStateS", 
    "as_showCounterS", 
    "changeFilter", 
    "changeSearchNameVehicle", 
    "switchCarouselType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta.as_setInitDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta.as_setStateS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta.as_showCounterS

- Kind: method
- Signature: (self, countText)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta.changeFilter

- Kind: method
- Signature: (self, groupId, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta.changeSearchNameVehicle

- Kind: method
- Signature: (self, inputText)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta.switchCarouselType

- Kind: method
- Signature: (self, selected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.SmartPopOverView — INHERITS → gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta.as_setInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta.as_setStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta.as_showCounterS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta.changeFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta.changeSearchNameVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta.switchCarouselType (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta — INHERITS → gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:29:06Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 8 relationships.
