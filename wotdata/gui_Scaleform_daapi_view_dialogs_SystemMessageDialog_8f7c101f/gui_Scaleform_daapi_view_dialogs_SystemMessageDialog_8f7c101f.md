# gui.Scaleform.daapi.view.dialogs.SystemMessageDialog runtime API

- Module: gui.Scaleform.daapi.view.dialogs.SystemMessageDialog
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:39Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.dialogs.SystemMessageDialog

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "SystemMessageDialog", 
    "SystemMessageDialogMeta", 
    "absolute_import"
  ]
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageDialog.SystemMessageDialog

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_dispose", 
    "_populate", 
    "onWindowClose"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta.SystemMessageDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageDialog.SystemMessageDialog._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SystemMessageDialog.SystemMessageDialog"
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageDialog.SystemMessageDialog._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SystemMessageDialog.SystemMessageDialog"
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageDialog.SystemMessageDialog.onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SystemMessageDialog.SystemMessageDialog"
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageDialog.SystemMessageDialogMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setInitDataS", 
    "as_setMessageDataS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageDialog.SystemMessageDialogMeta.as_setInitDataS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SystemMessageDialog.SystemMessageDialogMeta"
}

### gui.Scaleform.daapi.view.dialogs.SystemMessageDialog.SystemMessageDialogMeta.as_setMessageDataS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SystemMessageDialog.SystemMessageDialogMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.dialogs.SystemMessageDialog.SystemMessageDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.SystemMessageDialog.SystemMessageDialogMeta.as_setInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.SystemMessageDialog.SystemMessageDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.SystemMessageDialog.SystemMessageDialogMeta.as_setMessageDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.SystemMessageDialog.SystemMessageDialogMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.SystemMessageDialog.SystemMessageDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.SystemMessageDialog.SystemMessageDialog._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.SystemMessageDialog.SystemMessageDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.SystemMessageDialog.SystemMessageDialog._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.SystemMessageDialog.SystemMessageDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.SystemMessageDialog.SystemMessageDialog.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.SystemMessageDialog.SystemMessageDialog — INHERITS → gui.Scaleform.daapi.view.meta.SystemMessageDialogMeta.SystemMessageDialogMeta (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:39Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 7 relationships.
