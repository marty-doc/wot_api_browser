# gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:38:07Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "AbstractWindowView", 
    "ConfirmExchangeDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.AbstractWindowView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_populate", 
    "onTryClosing"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.AbstractWindowView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.AbstractWindowView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/AbstractWindowView.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.AbstractWindowView.onTryClosing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.AbstractWindowView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/abstract/AbstractWindowView.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.ConfirmExchangeDialogMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "as_setExchangeValuesS", 
    "as_updateS", 
    "exchange", 
    "onSelectedAmountChanged", 
    "openDiscountInfoPage"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.ConfirmExchangeDialogMeta.as_setExchangeValuesS

- Kind: method
- Signature: (self, goldValue, needItemsValue, discountsAmountApplied)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.ConfirmExchangeDialogMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "goldValue", 
      "needItemsValue", 
      "discountsAmountApplied"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ConfirmExchangeDialogMeta.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.ConfirmExchangeDialogMeta.as_updateS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.ConfirmExchangeDialogMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ConfirmExchangeDialogMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.ConfirmExchangeDialogMeta.exchange

- Kind: method
- Signature: (self, goldValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.ConfirmExchangeDialogMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "goldValue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ConfirmExchangeDialogMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.ConfirmExchangeDialogMeta.onSelectedAmountChanged

- Kind: method
- Signature: (self, goldValue, needItemsValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.ConfirmExchangeDialogMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "goldValue", 
      "needItemsValue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ConfirmExchangeDialogMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.ConfirmExchangeDialogMeta.openDiscountInfoPage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.ConfirmExchangeDialogMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ConfirmExchangeDialogMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.AbstractWindowView — INHERITS → gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.ConfirmExchangeDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.ConfirmExchangeDialogMeta.as_setExchangeValuesS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.ConfirmExchangeDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.ConfirmExchangeDialogMeta.as_updateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.ConfirmExchangeDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.ConfirmExchangeDialogMeta.exchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.ConfirmExchangeDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.ConfirmExchangeDialogMeta.onSelectedAmountChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.ConfirmExchangeDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.ConfirmExchangeDialogMeta.openDiscountInfoPage (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ConfirmExchangeDialogMeta.ConfirmExchangeDialogMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:38:07Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 9 relationships.
