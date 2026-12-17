# gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:40:27Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "AbstractWindowView", 
    "VehicleBuyWindowMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.AbstractWindowView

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

### gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.AbstractWindowView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.AbstractWindowView", 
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

### gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.AbstractWindowView.onTryClosing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.AbstractWindowView", 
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

### gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "as_setCreditsS", 
    "as_setGoldS", 
    "as_setInitDataS", 
    "as_setStateS", 
    "as_setTradeInWarningMessagegeS", 
    "as_updateTradeOffVehicleS", 
    "onTradeInClearVehicle", 
    "selectTab", 
    "stateChange", 
    "submit"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta.as_setCreditsS

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleBuyWindowMeta.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta.as_setGoldS

- Kind: method
- Signature: (self, gold)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gold"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleBuyWindowMeta.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta.as_setInitDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleBuyWindowMeta.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta.as_setStateS

- Kind: method
- Signature: (self, academyEnabled, schoolEnabled, freeEnabled, submitEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "academyEnabled", 
      "schoolEnabled", 
      "freeEnabled", 
      "submitEnabled"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleBuyWindowMeta.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta.as_setTradeInWarningMessagegeS

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleBuyWindowMeta.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta.as_updateTradeOffVehicleS

- Kind: method
- Signature: (self, vehicleBuyTradeOffVo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleBuyTradeOffVo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleBuyWindowMeta.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta.onTradeInClearVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleBuyWindowMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta.selectTab

- Kind: method
- Signature: (self, tabIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tabIndex"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleBuyWindowMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta.stateChange

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleBuyWindowMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta.submit

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/VehicleBuyWindowMeta.py", 
    "first_line": 11, 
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

- gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.AbstractWindowView — INHERITS → gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta.as_setCreditsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta.as_setGoldS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta.as_setInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta.as_setStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta.as_setTradeInWarningMessagegeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta.as_updateTradeOffVehicleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta.onTradeInClearVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta.selectTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta.stateChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta.submit (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:40:27Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 14 relationships.
