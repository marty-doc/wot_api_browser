# gui.Scaleform.daapi.view.meta.CustomizationItemsPopoverMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.CustomizationItemsPopoverMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:44Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.CustomizationItemsPopoverMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CustomizationItemsPopoverMeta", 
    "SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.meta.CustomizationItemsPopoverMeta.CustomizationItemsPopoverMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "as_getDPS", 
    "as_setHeaderDataS", 
    "as_showClearMessageS", 
    "onFilterChanged", 
    "remove", 
    "removeAll"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.meta.CustomizationItemsPopoverMeta.CustomizationItemsPopoverMeta.as_getDPS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CustomizationItemsPopoverMeta.CustomizationItemsPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.CustomizationItemsPopoverMeta.CustomizationItemsPopoverMeta.as_setHeaderDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CustomizationItemsPopoverMeta.CustomizationItemsPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.CustomizationItemsPopoverMeta.CustomizationItemsPopoverMeta.as_showClearMessageS

- Kind: method
- Signature: (self, isClear, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CustomizationItemsPopoverMeta.CustomizationItemsPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.CustomizationItemsPopoverMeta.CustomizationItemsPopoverMeta.onFilterChanged

- Kind: method
- Signature: (self, showHistoric, showNonHistoric, showFantastic)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CustomizationItemsPopoverMeta.CustomizationItemsPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.CustomizationItemsPopoverMeta.CustomizationItemsPopoverMeta.remove

- Kind: method
- Signature: (self, id, itemsList, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CustomizationItemsPopoverMeta.CustomizationItemsPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.CustomizationItemsPopoverMeta.CustomizationItemsPopoverMeta.removeAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CustomizationItemsPopoverMeta.CustomizationItemsPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.CustomizationItemsPopoverMeta.SmartPopOverView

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

- gui.Scaleform.daapi.view.meta.CustomizationItemsPopoverMeta.CustomizationItemsPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CustomizationItemsPopoverMeta.CustomizationItemsPopoverMeta.as_getDPS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CustomizationItemsPopoverMeta.CustomizationItemsPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CustomizationItemsPopoverMeta.CustomizationItemsPopoverMeta.as_setHeaderDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CustomizationItemsPopoverMeta.CustomizationItemsPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CustomizationItemsPopoverMeta.CustomizationItemsPopoverMeta.as_showClearMessageS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CustomizationItemsPopoverMeta.CustomizationItemsPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CustomizationItemsPopoverMeta.CustomizationItemsPopoverMeta.onFilterChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CustomizationItemsPopoverMeta.CustomizationItemsPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CustomizationItemsPopoverMeta.CustomizationItemsPopoverMeta.remove (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CustomizationItemsPopoverMeta.CustomizationItemsPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CustomizationItemsPopoverMeta.CustomizationItemsPopoverMeta.removeAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CustomizationItemsPopoverMeta.CustomizationItemsPopoverMeta — INHERITS → gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.CustomizationItemsPopoverMeta.SmartPopOverView — INHERITS → gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:44Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 8 relationships.
