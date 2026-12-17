# gui.Scaleform.daapi.view.meta.TrainingWindowMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.TrainingWindowMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:40:24Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.TrainingWindowMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "AbstractWindowView", 
    "TrainingWindowMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.TrainingWindowMeta.AbstractWindowView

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

### gui.Scaleform.daapi.view.meta.TrainingWindowMeta.AbstractWindowView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TrainingWindowMeta.AbstractWindowView", 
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

### gui.Scaleform.daapi.view.meta.TrainingWindowMeta.AbstractWindowView.onTryClosing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TrainingWindowMeta.AbstractWindowView", 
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

### gui.Scaleform.daapi.view.meta.TrainingWindowMeta.TrainingWindowMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "as_setDataS", 
    "updateTrainingRoom"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.TrainingWindowMeta.TrainingWindowMeta.as_setDataS

- Kind: method
- Signature: (self, info, mapsData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TrainingWindowMeta.TrainingWindowMeta", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "info", 
      "mapsData"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TrainingWindowMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.TrainingWindowMeta.TrainingWindowMeta.updateTrainingRoom

- Kind: method
- Signature: (self, key, time, isPrivate, description)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.TrainingWindowMeta.TrainingWindowMeta", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "key", 
      "time", 
      "isPrivate", 
      "description"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/TrainingWindowMeta.py", 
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

- gui.Scaleform.daapi.view.meta.TrainingWindowMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TrainingWindowMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TrainingWindowMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TrainingWindowMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TrainingWindowMeta.AbstractWindowView — INHERITS → gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.TrainingWindowMeta.TrainingWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TrainingWindowMeta.TrainingWindowMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TrainingWindowMeta.TrainingWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.TrainingWindowMeta.TrainingWindowMeta.updateTrainingRoom (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.TrainingWindowMeta.TrainingWindowMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:40:24Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.
