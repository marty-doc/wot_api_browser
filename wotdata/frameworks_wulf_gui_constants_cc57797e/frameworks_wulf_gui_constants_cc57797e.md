# frameworks.wulf.gui_constants runtime API

- Module: frameworks.wulf.gui_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:50Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### frameworks.wulf.gui_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CONST_CONTAINER", 
    "CaseType", 
    "ChildFlags", 
    "DateFormatType", 
    "Enum", 
    "NumberFormatType", 
    "PositionAnchor", 
    "RealFormatType", 
    "ShowingStatus", 
    "TimeFormatType", 
    "ViewEventType", 
    "ViewFlags", 
    "ViewStatus", 
    "WindowFlags", 
    "WindowLayer", 
    "WindowStatus", 
    "absolute_import"
  ]
}

### frameworks.wulf.gui_constants.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frameworks.wulf.gui_constants.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_constants.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.gui_constants.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_constants.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.gui_constants.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_constants.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.gui_constants.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_constants.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.gui_constants.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_constants.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.gui_constants.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_constants.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.gui_constants.CaseType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "LOWERCASE", 
    "UPPERCASE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### frameworks.wulf.gui_constants.ChildFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "AUTO_DESTROY", 
    "EMPTY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### frameworks.wulf.gui_constants.DateFormatType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "LONG_FORMAT", 
    "SHORT_FORMAT", 
    "YEAR_MONTH"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### frameworks.wulf.gui_constants.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frameworks.wulf.gui_constants.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_constants.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.gui_constants.NumberFormatType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "GOLD", 
    "INTEGRAL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### frameworks.wulf.gui_constants.PositionAnchor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BOTTOM", 
    "LEFT", 
    "RIGHT", 
    "TOP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### frameworks.wulf.gui_constants.RealFormatType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "FRACTIONAL", 
    "WO_ZERO_DIGITS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### frameworks.wulf.gui_constants.ShowingStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "HIDDEN", 
    "HIDING", 
    "SHOWING", 
    "SHOWN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### frameworks.wulf.gui_constants.TimeFormatType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "LONG_FORMAT", 
    "SHORT_FORMAT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### frameworks.wulf.gui_constants.ViewEventType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CONTEXT_MENU", 
    "DROP_DOWN", 
    "POP_OVER", 
    "TOOLTIP", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### frameworks.wulf.gui_constants.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### frameworks.wulf.gui_constants.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frameworks.wulf.gui_constants.ViewFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/gui_constants.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frameworks.wulf.gui_constants.ViewStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### frameworks.wulf.gui_constants.WindowFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### frameworks.wulf.gui_constants.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### frameworks.wulf.gui_constants.WindowStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- frameworks.wulf.gui_constants.CONST_CONTAINER — DECLARES_METHOD → frameworks.wulf.gui_constants.CONST_CONTAINER.ALL (Runtime class dictionary)
- frameworks.wulf.gui_constants.CONST_CONTAINER — DECLARES_METHOD → frameworks.wulf.gui_constants.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- frameworks.wulf.gui_constants.CONST_CONTAINER — DECLARES_METHOD → frameworks.wulf.gui_constants.CONST_CONTAINER.getIterator (Runtime class dictionary)
- frameworks.wulf.gui_constants.CONST_CONTAINER — DECLARES_METHOD → frameworks.wulf.gui_constants.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- frameworks.wulf.gui_constants.CONST_CONTAINER — DECLARES_METHOD → frameworks.wulf.gui_constants.CONST_CONTAINER.hasKey (Runtime class dictionary)
- frameworks.wulf.gui_constants.CONST_CONTAINER — DECLARES_METHOD → frameworks.wulf.gui_constants.CONST_CONTAINER.hasValue (Runtime class dictionary)
- frameworks.wulf.gui_constants.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- frameworks.wulf.gui_constants.CaseType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frameworks.wulf.gui_constants.ChildFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frameworks.wulf.gui_constants.DateFormatType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frameworks.wulf.gui_constants.Enum — DECLARES_METHOD → frameworks.wulf.gui_constants.Enum._convert (Runtime class dictionary)
- frameworks.wulf.gui_constants.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- frameworks.wulf.gui_constants.NumberFormatType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frameworks.wulf.gui_constants.PositionAnchor — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frameworks.wulf.gui_constants.RealFormatType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frameworks.wulf.gui_constants.ShowingStatus — INHERITS → enum.Enum (Runtime class __bases__)
- frameworks.wulf.gui_constants.TimeFormatType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frameworks.wulf.gui_constants.ViewEventType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frameworks.wulf.gui_constants.ViewFlags — DECLARES_METHOD → frameworks.wulf.gui_constants.ViewFlags.getViewType (Runtime class dictionary)
- frameworks.wulf.gui_constants.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frameworks.wulf.gui_constants.ViewStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frameworks.wulf.gui_constants.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frameworks.wulf.gui_constants.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frameworks.wulf.gui_constants.WindowStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:50Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 24 relationships.
