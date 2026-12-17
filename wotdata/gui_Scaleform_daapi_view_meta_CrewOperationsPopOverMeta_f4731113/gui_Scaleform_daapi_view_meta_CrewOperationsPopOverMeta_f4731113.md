# gui.Scaleform.daapi.view.meta.CrewOperationsPopOverMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.CrewOperationsPopOverMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:38:10Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.CrewOperationsPopOverMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "CrewOperationsPopOverMeta", 
    "SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.meta.CrewOperationsPopOverMeta.CrewOperationsPopOverMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "as_updateS", 
    "invokeOperation", 
    "onToggleClick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.meta.CrewOperationsPopOverMeta.CrewOperationsPopOverMeta.as_updateS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrewOperationsPopOverMeta.CrewOperationsPopOverMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrewOperationsPopOverMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrewOperationsPopOverMeta.CrewOperationsPopOverMeta.invokeOperation

- Kind: method
- Signature: (self, operationName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrewOperationsPopOverMeta.CrewOperationsPopOverMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "operationName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrewOperationsPopOverMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrewOperationsPopOverMeta.CrewOperationsPopOverMeta.onToggleClick

- Kind: method
- Signature: (self, operationName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.CrewOperationsPopOverMeta.CrewOperationsPopOverMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "operationName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CrewOperationsPopOverMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.meta.CrewOperationsPopOverMeta.SmartPopOverView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.CrewOperationsPopOverMeta.CrewOperationsPopOverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrewOperationsPopOverMeta.CrewOperationsPopOverMeta.as_updateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrewOperationsPopOverMeta.CrewOperationsPopOverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrewOperationsPopOverMeta.CrewOperationsPopOverMeta.invokeOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrewOperationsPopOverMeta.CrewOperationsPopOverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.CrewOperationsPopOverMeta.CrewOperationsPopOverMeta.onToggleClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.CrewOperationsPopOverMeta.CrewOperationsPopOverMeta — INHERITS → gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.CrewOperationsPopOverMeta.SmartPopOverView — INHERITS → gui.Scaleform.daapi.view.meta.SmartPopOverViewMeta.SmartPopOverViewMeta (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:38:10Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 5 relationships.
