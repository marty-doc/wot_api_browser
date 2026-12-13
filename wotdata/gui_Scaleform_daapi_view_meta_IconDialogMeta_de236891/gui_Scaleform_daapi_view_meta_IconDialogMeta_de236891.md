# gui.Scaleform.daapi.view.meta.IconDialogMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.IconDialogMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:48Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.IconDialogMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "IconDialogMeta", 
    "SimpleDialog"
  ]
}

### gui.Scaleform.daapi.view.meta.IconDialogMeta.IconDialogMeta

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

### gui.Scaleform.daapi.view.meta.IconDialogMeta.IconDialogMeta.as_setIconS

- Kind: method
- Signature: (self, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.IconDialogMeta.IconDialogMeta"
}

### gui.Scaleform.daapi.view.meta.IconDialogMeta.SimpleDialog

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_SimpleDialog__setMessage", 
    "_callHandler", 
    "_dispose", 
    "_populate", 
    "_timerCallback", 
    "getCurrentScope", 
    "onButtonClick", 
    "onWindowClose"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.IconDialogMeta.SimpleDialog._SimpleDialog__setMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.IconDialogMeta.SimpleDialog"
}

### gui.Scaleform.daapi.view.meta.IconDialogMeta.SimpleDialog._callHandler

- Kind: method
- Signature: (self, buttonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.IconDialogMeta.SimpleDialog"
}

### gui.Scaleform.daapi.view.meta.IconDialogMeta.SimpleDialog._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.IconDialogMeta.SimpleDialog"
}

### gui.Scaleform.daapi.view.meta.IconDialogMeta.SimpleDialog._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.IconDialogMeta.SimpleDialog"
}

### gui.Scaleform.daapi.view.meta.IconDialogMeta.SimpleDialog._timerCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.IconDialogMeta.SimpleDialog"
}

### gui.Scaleform.daapi.view.meta.IconDialogMeta.SimpleDialog.getCurrentScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.IconDialogMeta.SimpleDialog"
}

### gui.Scaleform.daapi.view.meta.IconDialogMeta.SimpleDialog.onButtonClick

- Kind: method
- Signature: (self, buttonId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.IconDialogMeta.SimpleDialog"
}

### gui.Scaleform.daapi.view.meta.IconDialogMeta.SimpleDialog.onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.IconDialogMeta.SimpleDialog"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.IconDialogMeta.IconDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.IconDialogMeta.IconDialogMeta.as_setIconS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.IconDialogMeta.IconDialogMeta — INHERITS → gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialog (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.IconDialogMeta.SimpleDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.IconDialogMeta.SimpleDialog._SimpleDialog__setMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.IconDialogMeta.SimpleDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.IconDialogMeta.SimpleDialog._callHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.IconDialogMeta.SimpleDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.IconDialogMeta.SimpleDialog._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.IconDialogMeta.SimpleDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.IconDialogMeta.SimpleDialog._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.IconDialogMeta.SimpleDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.IconDialogMeta.SimpleDialog._timerCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.IconDialogMeta.SimpleDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.IconDialogMeta.SimpleDialog.getCurrentScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.IconDialogMeta.SimpleDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.IconDialogMeta.SimpleDialog.onButtonClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.IconDialogMeta.SimpleDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.IconDialogMeta.SimpleDialog.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.IconDialogMeta.SimpleDialog — INHERITS → gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:48Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 11 relationships.
