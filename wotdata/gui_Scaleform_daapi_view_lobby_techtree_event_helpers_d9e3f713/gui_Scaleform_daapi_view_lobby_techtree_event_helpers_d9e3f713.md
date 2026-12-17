# gui.Scaleform.daapi.view.lobby.techtree.event_helpers runtime API

- Module: gui.Scaleform.daapi.view.lobby.techtree.event_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:35:33Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.techtree.event_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "R", 
    "TechTreeFormatters", 
    "absolute_import", 
    "backport", 
    "getTimeStructInLocal"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.event_helpers.TechTreeFormatters

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_TechTreeFormatters__getDateTimeText", 
    "getActionInfoStr"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.event_helpers.TechTreeFormatters._TechTreeFormatters__getDateTimeText

- Kind: method
- Signature: (dateTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.event_helpers.TechTreeFormatters", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dateTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/event_helpers.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.event_helpers.TechTreeFormatters.getActionInfoStr

- Kind: method
- Signature: (title, finishTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.event_helpers.TechTreeFormatters", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "title", 
      "finishTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/event_helpers.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.event_helpers.getTimeStructInLocal

- Kind: function
- Signature: (timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "timestamp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 260, 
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

- gui.Scaleform.daapi.view.lobby.techtree.event_helpers.TechTreeFormatters — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.event_helpers.TechTreeFormatters._TechTreeFormatters__getDateTimeText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.event_helpers.TechTreeFormatters — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.event_helpers.TechTreeFormatters.getActionInfoStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.event_helpers.TechTreeFormatters — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.event_helpers — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:35:33Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 4 relationships.
