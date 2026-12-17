# gui.Scaleform.daapi.view.meta.ModuleInfoMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.ModuleInfoMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:39:02Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.ModuleInfoMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "AbstractWindowView", 
    "ModuleInfoMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.ModuleInfoMeta.AbstractWindowView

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

### gui.Scaleform.daapi.view.meta.ModuleInfoMeta.AbstractWindowView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ModuleInfoMeta.AbstractWindowView", 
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

### gui.Scaleform.daapi.view.meta.ModuleInfoMeta.AbstractWindowView.onTryClosing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ModuleInfoMeta.AbstractWindowView", 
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

### gui.Scaleform.daapi.view.meta.ModuleInfoMeta.ModuleInfoMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "as_setModuleInfoS", 
    "onCancelClick"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.meta.ModuleInfoMeta.ModuleInfoMeta.as_setModuleInfoS

- Kind: method
- Signature: (self, moduleInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ModuleInfoMeta.ModuleInfoMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "moduleInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ModuleInfoMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.ModuleInfoMeta.ModuleInfoMeta.onCancelClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ModuleInfoMeta.ModuleInfoMeta", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/ModuleInfoMeta.py", 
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

- gui.Scaleform.daapi.view.meta.ModuleInfoMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ModuleInfoMeta.AbstractWindowView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ModuleInfoMeta.AbstractWindowView — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ModuleInfoMeta.AbstractWindowView.onTryClosing (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ModuleInfoMeta.AbstractWindowView — INHERITS → gui.Scaleform.daapi.view.meta.WindowViewMeta.WindowViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.ModuleInfoMeta.ModuleInfoMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ModuleInfoMeta.ModuleInfoMeta.as_setModuleInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ModuleInfoMeta.ModuleInfoMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ModuleInfoMeta.ModuleInfoMeta.onCancelClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ModuleInfoMeta.ModuleInfoMeta — INHERITS → gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:39:02Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.
