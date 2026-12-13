# gui.Scaleform.daapi.view.dialogs.SimpleDialog runtime API

- Module: gui.Scaleform.daapi.view.dialogs.SimpleDialog
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:26:39Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.dialogs.SimpleDialog

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BigWorld", 
    "DIALOG_BUTTON_ID", 
    "ScopeTemplates", 
    "SimpleDialog", 
    "SimpleDialogMeta", 
    "absolute_import"
  ]
}

### gui.Scaleform.daapi.view.dialogs.SimpleDialog.DIALOG_BUTTON_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CLOSE", 
    "HYPERLINK", 
    "SUBMIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialog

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

### gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialog._SimpleDialog__setMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialog"
}

### gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialog._callHandler

- Kind: method
- Signature: (self, buttonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialog"
}

### gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialog._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialog"
}

### gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialog._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialog"
}

### gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialog._timerCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialog"
}

### gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialog.getCurrentScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialog"
}

### gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialog.onButtonClick

- Kind: method
- Signature: (self, buttonId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialog"
}

### gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialog.onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialog"
}

### gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialogMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "as_setButtonEnablingS", 
    "as_setButtonFocusS", 
    "as_setButtonsS", 
    "as_setTextS", 
    "as_setTitleS", 
    "onButtonClick"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialogMeta.as_setButtonEnablingS

- Kind: method
- Signature: (self, id, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialogMeta"
}

### gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialogMeta.as_setButtonFocusS

- Kind: method
- Signature: (self, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialogMeta"
}

### gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialogMeta.as_setButtonsS

- Kind: method
- Signature: (self, buttonNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialogMeta"
}

### gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialogMeta.as_setTextS

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialogMeta"
}

### gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialogMeta.as_setTitleS

- Kind: method
- Signature: (self, title)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialogMeta"
}

### gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialogMeta.onButtonClick

- Kind: method
- Signature: (self, buttonId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialogMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.dialogs.SimpleDialog.DIALOG_BUTTON_ID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialogMeta.as_setButtonEnablingS (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialogMeta.as_setButtonFocusS (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialogMeta.as_setButtonsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialogMeta.as_setTextS (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialogMeta.as_setTitleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialogMeta.onButtonClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialogMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialog._SimpleDialog__setMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialog._callHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialog._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialog._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialog._timerCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialog.getCurrentScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialog.onButtonClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialog — DECLARES_METHOD → gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialog.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.SimpleDialog.SimpleDialog — INHERITS → gui.Scaleform.daapi.view.meta.SimpleDialogMeta.SimpleDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.SimpleDialog — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.dialogs.SimpleDialog — IMPORTS → gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:26:39Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 19 relationships.
