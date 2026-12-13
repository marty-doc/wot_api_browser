# gui.Scaleform.daapi.view.meta.AcousticPopoverMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.AcousticPopoverMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:33Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.AcousticPopoverMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AcousticPopoverMeta", 
    "SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.meta.AcousticPopoverMeta.AcousticPopoverMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "as_onItemPlayS", 
    "as_onItemSelectS", 
    "as_setDataS", 
    "as_setEnableS", 
    "as_updateBtnEnabledS", 
    "onActionStart", 
    "onSpeakerClick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.meta.AcousticPopoverMeta.AcousticPopoverMeta.as_onItemPlayS

- Kind: method
- Signature: (self, itemsID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.AcousticPopoverMeta.AcousticPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.AcousticPopoverMeta.AcousticPopoverMeta.as_onItemSelectS

- Kind: method
- Signature: (self, itemsID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.AcousticPopoverMeta.AcousticPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.AcousticPopoverMeta.AcousticPopoverMeta.as_setDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.AcousticPopoverMeta.AcousticPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.AcousticPopoverMeta.AcousticPopoverMeta.as_setEnableS

- Kind: method
- Signature: (self, isEnable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.AcousticPopoverMeta.AcousticPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.AcousticPopoverMeta.AcousticPopoverMeta.as_updateBtnEnabledS

- Kind: method
- Signature: (self, btnId, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.AcousticPopoverMeta.AcousticPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.AcousticPopoverMeta.AcousticPopoverMeta.onActionStart

- Kind: method
- Signature: (self, actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.AcousticPopoverMeta.AcousticPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.AcousticPopoverMeta.AcousticPopoverMeta.onSpeakerClick

- Kind: method
- Signature: (self, speakerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.AcousticPopoverMeta.AcousticPopoverMeta"
}

### gui.Scaleform.daapi.view.meta.AcousticPopoverMeta.SmartPopOverView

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

- gui.Scaleform.daapi.view.meta.AcousticPopoverMeta.AcousticPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.AcousticPopoverMeta.AcousticPopoverMeta.as_onItemPlayS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.AcousticPopoverMeta.AcousticPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.AcousticPopoverMeta.AcousticPopoverMeta.as_onItemSelectS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.AcousticPopoverMeta.AcousticPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.AcousticPopoverMeta.AcousticPopoverMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.AcousticPopoverMeta.AcousticPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.AcousticPopoverMeta.AcousticPopoverMeta.as_setEnableS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.AcousticPopoverMeta.AcousticPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.AcousticPopoverMeta.AcousticPopoverMeta.as_updateBtnEnabledS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.AcousticPopoverMeta.AcousticPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.AcousticPopoverMeta.AcousticPopoverMeta.onActionStart (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.AcousticPopoverMeta.AcousticPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.AcousticPopoverMeta.AcousticPopoverMeta.onSpeakerClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.AcousticPopoverMeta.AcousticPopoverMeta — INHERITS → gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.AcousticPopoverMeta.SmartPopOverView — INHERITS → gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:33Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 9 relationships.
