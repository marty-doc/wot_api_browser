# gui.impl.lobby.hangar.sub_views.veh_param_helpers runtime API

- Module: gui.impl.lobby.hangar.sub_views.veh_param_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:21:45Z
- Symbols: 32
- Resources: 0

## Runtime symbols

### gui.impl.lobby.hangar.sub_views.veh_param_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "BuffIconType", 
    "FORMAT_SETTINGS", 
    "HighlightType", 
    "KPI", 
    "KPI_FORMATTERS", 
    "MAX_RELATIVE_VALUE", 
    "PARAM_STATE", 
    "SMART_ROUND_PARAMS", 
    "_EQUAL_TO_ZERO_LITERAL", 
    "_NUMBER_DIGITS", 
    "_STATE_COLOR_MAP", 
    "_applyFormat", 
    "_cutDigits", 
    "_mapStateToHighlight", 
    "absolute_import", 
    "backport", 
    "basestring", 
    "colorize", 
    "formatAdditionalParameter", 
    "formatParameterValue", 
    "getGroupIcon", 
    "getMaxValue", 
    "hasGroupPenalties", 
    "hasNegativeEffect", 
    "hasPositiveEffect", 
    "json", 
    "kpiFormatValue", 
    "round"
  ]
}

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.BuffIconType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DECREASE", 
    "INCREASE", 
    "MIXED", 
    "NONE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.HighlightType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DECREASE", 
    "INCREASE", 
    "NONE", 
    "SITUATIONAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "Name", 
    "Type", 
    "_KPI__isDebuff", 
    "_KPI__isSituational", 
    "_KPI__name", 
    "_KPI__specValue", 
    "_KPI__type", 
    "_KPI__value", 
    "_KPI__vehicleTypes", 
    "getDescriptionR", 
    "getLongDescriptionR", 
    "isDebuff", 
    "isPositive", 
    "name", 
    "situational", 
    "specValue", 
    "type", 
    "value", 
    "vehicleTypes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI.getDescriptionR

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/__init__.py", 
    "first_line": 617, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI.getLongDescriptionR

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/__init__.py", 
    "first_line": 623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI.isDebuff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI"
}

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI.isPositive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI"
}

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI"
}

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI.situational

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI"
}

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI.specValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI"
}

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI"
}

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI"
}

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI.vehicleTypes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI"
}

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.MAX_RELATIVE_VALUE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.PARAM_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BETTER", 
    "NORMAL", 
    "NOT_APPLICABLE", 
    "SITUATIONAL", 
    "WORSE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.sub_views.veh_param_helpers._EQUAL_TO_ZERO_LITERAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.hangar.sub_views.veh_param_helpers._NUMBER_DIGITS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.hangar.sub_views.veh_param_helpers._applyFormat

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "value", 
      "state", 
      "settings", 
      "doSmartRound", 
      "isColorize", 
      "nDigits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "2"
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/sub_views/veh_param_helpers.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.sub_views.veh_param_helpers._cutDigits

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "value", 
      "nDigits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "2"
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/sub_views/veh_param_helpers.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.sub_views.veh_param_helpers._mapStateToHighlight

- Kind: function
- Signature: (state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/sub_views/veh_param_helpers.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.basestring

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Type basestring cannot be instantiated; it is the base for str and unicode.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.colorize

- Kind: function
- Signature: (paramStr, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "paramStr", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/sub_views/veh_param_helpers.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.formatAdditionalParameter

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "parameter", 
      "isApproximately"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/sub_views/veh_param_helpers.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.formatParameterValue

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "parameterName", 
      "paramValue", 
      "applyFormatting", 
      "parameterState", 
      "formatSettings", 
      "allowSmartRound", 
      "showZeroDiff", 
      "isColorize", 
      "nDigits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "", 
      "", 
      "True", 
      "False", 
      "True", 
      "2"
    ], 
    "filename": "scripts/client/gui/impl/lobby/hangar/sub_views/veh_param_helpers.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.getGroupIcon

- Kind: function
- Signature: (parameter, comparator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "parameter", 
      "comparator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/sub_views/veh_param_helpers.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.getMaxValue

- Kind: function
- Signature: (value, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "value", 
      "delta"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/sub_views/veh_param_helpers.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.hasGroupPenalties

- Kind: function
- Signature: (groupName, comparator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "groupName", 
      "comparator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_helper.py", 
    "first_line": 596, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.hasNegativeEffect

- Kind: function
- Signature: (groupName, comparator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "groupName", 
      "comparator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_helper.py", 
    "first_line": 613, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.hasPositiveEffect

- Kind: function
- Signature: (groupName, comparator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "groupName", 
      "comparator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_helper.py", 
    "first_line": 617, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.kpiFormatValue

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "kpiName", 
      "value", 
      "addEnding"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/__init__.py", 
    "first_line": 642, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.hangar.sub_views.veh_param_helpers.round

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "number", 
      "ndigits"
    ], 
    "code_flags": 8259, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/builtins/newround.py", 
    "first_line": 13, 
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

- gui.impl.lobby.hangar.sub_views.veh_param_helpers.BuffIconType — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.hangar.sub_views.veh_param_helpers.HighlightType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI.getDescriptionR (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI — DECLARES_METHOD → gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI.getLongDescriptionR (Runtime class dictionary)
- gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI — DECLARES_PROPERTY → gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI.isDebuff (Runtime property descriptor)
- gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI — DECLARES_PROPERTY → gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI.isPositive (Runtime property descriptor)
- gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI — DECLARES_PROPERTY → gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI.name (Runtime property descriptor)
- gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI — DECLARES_PROPERTY → gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI.situational (Runtime property descriptor)
- gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI — DECLARES_PROPERTY → gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI.specValue (Runtime property descriptor)
- gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI — DECLARES_PROPERTY → gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI.type (Runtime property descriptor)
- gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI — DECLARES_PROPERTY → gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI.value (Runtime property descriptor)
- gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI — DECLARES_PROPERTY → gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI.vehicleTypes (Runtime property descriptor)
- gui.impl.lobby.hangar.sub_views.veh_param_helpers.KPI — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.sub_views.veh_param_helpers.PARAM_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.sub_views.veh_param_helpers.basestring — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.sub_views.veh_param_helpers — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.hangar.sub_views.veh_param_helpers — IMPORTS → json (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:21:45Z | runtime_introspection | Read-only REPL inventory: 32 symbols and 17 relationships.
