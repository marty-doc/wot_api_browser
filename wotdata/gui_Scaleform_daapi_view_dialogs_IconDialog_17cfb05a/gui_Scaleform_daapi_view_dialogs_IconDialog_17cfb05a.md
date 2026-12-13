# gui.Scaleform.daapi.view.dialogs.IconDialog runtime API

- Module: gui.Scaleform.daapi.view.dialogs.IconDialog
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:38Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.dialogs.IconDialog

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "IconDialog", 
    "IconDialogMeta", 
    "absolute_import"
  ]
}

### gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialog

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_dispose", 
    "_populate"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.IconDialogMeta.IconDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialog._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialog"
}

### gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialog._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialog"
}

### gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialogMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "as_setIconS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialog"
  ]
}

### gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialogMeta.as_setIconS

- Kind: method
- Signature: (self, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialogMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialogMeta.as_setIconS (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialogMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialog (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialog._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialog._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialog — INHERITS → gui.Scaleform.daapi.view.meta.IconDialogMeta.IconDialogMeta (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:38Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 5 relationships.
