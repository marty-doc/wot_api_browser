# gui.Scaleform.daapi.view.meta.IconPriceDialogMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.IconPriceDialogMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:49Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.IconPriceDialogMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "IconDialog", 
    "IconPriceDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.IconPriceDialogMeta.IconDialog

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

### gui.Scaleform.daapi.view.meta.IconPriceDialogMeta.IconDialog._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.IconPriceDialogMeta.IconDialog"
}

### gui.Scaleform.daapi.view.meta.IconPriceDialogMeta.IconDialog._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.IconPriceDialogMeta.IconDialog"
}

### gui.Scaleform.daapi.view.meta.IconPriceDialogMeta.IconPriceDialogMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "as_setMessagePriceS", 
    "as_setOperationAllowedS", 
    "as_setPriceLabelS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialog"
  ]
}

### gui.Scaleform.daapi.view.meta.IconPriceDialogMeta.IconPriceDialogMeta.as_setMessagePriceS

- Kind: method
- Signature: (self, dialogData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.IconPriceDialogMeta.IconPriceDialogMeta"
}

### gui.Scaleform.daapi.view.meta.IconPriceDialogMeta.IconPriceDialogMeta.as_setOperationAllowedS

- Kind: method
- Signature: (self, isAllowed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.IconPriceDialogMeta.IconPriceDialogMeta"
}

### gui.Scaleform.daapi.view.meta.IconPriceDialogMeta.IconPriceDialogMeta.as_setPriceLabelS

- Kind: method
- Signature: (self, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.IconPriceDialogMeta.IconPriceDialogMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.IconPriceDialogMeta.IconDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.IconPriceDialogMeta.IconDialog._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.IconPriceDialogMeta.IconDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.IconPriceDialogMeta.IconDialog._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.IconPriceDialogMeta.IconDialog — INHERITS → gui.Scaleform.daapi.view.meta.IconDialogMeta.IconDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.IconPriceDialogMeta.IconPriceDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.IconPriceDialogMeta.IconPriceDialogMeta.as_setMessagePriceS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.IconPriceDialogMeta.IconPriceDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.IconPriceDialogMeta.IconPriceDialogMeta.as_setOperationAllowedS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.IconPriceDialogMeta.IconPriceDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.IconPriceDialogMeta.IconPriceDialogMeta.as_setPriceLabelS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.IconPriceDialogMeta.IconPriceDialogMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.IconDialog.IconDialog (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:49Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 7 relationships.
