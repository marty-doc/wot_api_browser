# gui.Scaleform.daapi.view.lobby.components.CalendarComponent runtime API

- Module: gui.Scaleform.daapi.view.lobby.components.CalendarComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:30:28Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.components.CalendarComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CalendarComponent", 
    "CalendarMeta", 
    "Event", 
    "EventManager", 
    "absolute_import", 
    "backport"
  ]
}

### gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_dispose", 
    "formatYMHeader", 
    "onDateSelected", 
    "onMonthChanged"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.CalendarMeta.CalendarMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarComponent._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/components/CalendarComponent.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarComponent.formatYMHeader

- Kind: method
- Signature: (self, rawDate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rawDate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/components/CalendarComponent.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarComponent.onDateSelected

- Kind: method
- Signature: (self, rawDate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rawDate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/components/CalendarComponent.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarComponent.onMonthChanged

- Kind: method
- Signature: (self, rawDate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rawDate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/components/CalendarComponent.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "as_openMonthS", 
    "as_selectDateS", 
    "as_setDayTooltipTypeS", 
    "as_setHighlightedDaysS", 
    "as_setMaxAvailableDateS", 
    "as_setMinAvailableDateS", 
    "formatYMHeader", 
    "onDateSelected", 
    "onMonthChanged"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarMeta.as_openMonthS

- Kind: method
- Signature: (self, rawDate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rawDate"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CalendarMeta.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarMeta.as_selectDateS

- Kind: method
- Signature: (self, rawDate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rawDate"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CalendarMeta.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarMeta.as_setDayTooltipTypeS

- Kind: method
- Signature: (self, tooltipType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tooltipType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CalendarMeta.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarMeta.as_setHighlightedDaysS

- Kind: method
- Signature: (self, hightlightedTimestamps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hightlightedTimestamps"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CalendarMeta.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarMeta.as_setMaxAvailableDateS

- Kind: method
- Signature: (self, rawDate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rawDate"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CalendarMeta.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarMeta.as_setMinAvailableDateS

- Kind: method
- Signature: (self, rawDate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rawDate"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CalendarMeta.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarMeta.formatYMHeader

- Kind: method
- Signature: (self, rawDate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rawDate"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CalendarMeta.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarMeta.onDateSelected

- Kind: method
- Signature: (self, rawDate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rawDate"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CalendarMeta.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarMeta.onMonthChanged

- Kind: method
- Signature: (self, rawDate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarMeta", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rawDate"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/meta/CalendarMeta.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.components.CalendarComponent.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### gui.Scaleform.daapi.view.lobby.components.CalendarComponent.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.components.CalendarComponent.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.components.CalendarComponent.EventManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.components.CalendarComponent.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.components.CalendarComponent.EventManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.components.CalendarComponent.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.components.CalendarComponent.EventManager"
}

### gui.Scaleform.daapi.view.lobby.components.CalendarComponent.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.components.CalendarComponent.EventManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 162, 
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

- gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarComponent._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarComponent.formatYMHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarComponent.onDateSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarComponent — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarComponent.onMonthChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarComponent — INHERITS → gui.Scaleform.daapi.view.meta.CalendarMeta.CalendarMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarMeta.as_openMonthS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarMeta.as_selectDateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarMeta.as_setDayTooltipTypeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarMeta.as_setHighlightedDaysS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarMeta.as_setMaxAvailableDateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarMeta.as_setMinAvailableDateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarMeta.formatYMHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarMeta.onDateSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarMeta.onMonthChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.components.CalendarComponent.CalendarMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.components.CalendarComponent.EventManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.components.CalendarComponent.EventManager.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.components.CalendarComponent.EventManager — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.components.CalendarComponent.EventManager.register (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.components.CalendarComponent.EventManager — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.components.CalendarComponent.EventManager.hasAnyListener (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.components.CalendarComponent.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.components.CalendarComponent.Event — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.components.CalendarComponent.Event.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.components.CalendarComponent.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.components.CalendarComponent — IMPORTS → gui.impl.backport (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:30:28Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 22 relationships.
