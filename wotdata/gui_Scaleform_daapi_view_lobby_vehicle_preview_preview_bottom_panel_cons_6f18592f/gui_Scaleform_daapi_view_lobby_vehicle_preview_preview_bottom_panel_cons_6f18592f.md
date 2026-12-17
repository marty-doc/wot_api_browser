# gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants runtime API

- Module: gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:36:52Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "Enum", 
    "ITEM_PACK_OBTAINING_METHOD_INFO", 
    "ObtainingMethodInfo", 
    "ObtainingMethods", 
    "R", 
    "SHOWCASE_STYLE_OBTAINING_METHOD_INFO", 
    "_Enum", 
    "_logger", 
    "absolute_import", 
    "getItemPackObtainingInfo", 
    "getShowcaseStyleObtainingInfo", 
    "logging", 
    "namedtuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.Enum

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.Enum", 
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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethodInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ObtainingMethodInfo(confirmation_key, btn_label)

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "btn_label", 
    "confirmation_key"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethodInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethodInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethodInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ObtainingMethodInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethodInfo", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethodInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ObtainingMethodInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethodInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethodInfo.btn_label

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethodInfo"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethodInfo.confirmation_key

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethodInfo"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethods

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BUY", 
    "OBTAIN_FOR_COINS", 
    "OBTAIN_FOR_FREE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants._Enum"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants._Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "hasValue"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants._Enum.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants._Enum", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/preview_bottom_panel_constants.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.getItemPackObtainingInfo

- Kind: function
- Signature: (obtainingMethod=buy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obtainingMethod"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "buy"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/preview_bottom_panel_constants.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.getShowcaseStyleObtainingInfo

- Kind: function
- Signature: (obtainingMethod=buy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obtainingMethod"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "buy"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/preview_bottom_panel_constants.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.Enum — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.Enum._convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethodInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethodInfo._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethodInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethodInfo._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethodInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethodInfo._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethodInfo — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethodInfo.btn_label (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethodInfo — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethodInfo.confirmation_key (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethodInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants.ObtainingMethods — INHERITS → gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants._Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants._Enum — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants._Enum.hasValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants._Enum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:36:52Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 13 relationships.
