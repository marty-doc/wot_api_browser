# gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:40:48Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "AbstractWindowView", 
    "VehicleSellDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.AbstractWindowView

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

### gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.AbstractWindowView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.AbstractWindowView", 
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

### gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.AbstractWindowView.onTryClosing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.AbstractWindowView", 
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

### gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "as_enableButtonS", 
    "as_setControlQuestionDataS", 
    "as_setDataS", 
    "as_setSellEnabledS", 
    "as_setTotalS", 
    "as_updateAccountMoneyS", 
    "as_visibleControlBlockS", 
    "onSelectionChanged", 
    "sell", 
    "setCrewDismissal", 
    "setDialogSettings", 
    "setUserInput"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta.as_enableButtonS

- Kind: method
- Signature: (self, value, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "tooltip"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleSellDialogMeta.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta.as_setControlQuestionDataS

- Kind: method
- Signature: (self, isGold, value, question)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isGold", 
      "value", 
      "question"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleSellDialogMeta.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta.as_setDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleSellDialogMeta.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta.as_setSellEnabledS

- Kind: method
- Signature: (self, value, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "value", 
      "message"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleSellDialogMeta.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta.as_setTotalS

- Kind: method
- Signature: (self, common, total)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "common", 
      "total"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleSellDialogMeta.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta.as_updateAccountMoneyS

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currency", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleSellDialogMeta.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta.as_visibleControlBlockS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleSellDialogMeta.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta.onSelectionChanged

- Kind: method
- Signature: (self, itemID, toInventory, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemID", 
      "toInventory", 
      "currency"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleSellDialogMeta.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta.sell

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleSellDialogMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta.setCrewDismissal

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleSellDialogMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta.setDialogSettings

- Kind: method
- Signature: (self, isOpen)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isOpen"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleSellDialogMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta.setUserInput

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleSellDialogMeta.py", 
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

- gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.AbstractWindowView — INHERITS → gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta.as_enableButtonS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta.as_setControlQuestionDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta.as_setSellEnabledS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta.as_setTotalS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta.as_updateAccountMoneyS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta.as_visibleControlBlockS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta.onSelectionChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta.sell (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta.setCrewDismissal (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta.setDialogSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta.setUserInput (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleSellDialogMeta.VehicleSellDialogMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:40:48Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 16 relationships.
