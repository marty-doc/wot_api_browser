# gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper runtime API

- Module: gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:33:49Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "NamedTuple", 
    "TYPE_CHECKING", 
    "TokenConvertionData", 
    "TrackVisitor", 
    "absolute_import", 
    "convertTokens", 
    "convertTokensInBonusData", 
    "deepcopy", 
    "getBonusDataFromOneOfBonuses", 
    "round_py2_style_int", 
    "viewkeys", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.NamedTuple

- Kind: function
- Signature: (typename, fields)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "typename", 
      "fields"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/typing-3.10.0.0/typing.py", 
    "first_line": 2237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.TokenConvertionData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.TokenConvertionData"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.TrackVisitor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "onAllOf", 
    "onGroup", 
    "onOneOf"
  ], 
  "bases": [
    "optional_bonuses.NodeVisitor"
  ]
}

### gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.TrackVisitor.onAllOf

- Kind: method
- Signature: (self, storage, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.TrackVisitor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "storage", 
      "values"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/optional_bonuses.py", 
    "first_line": 907, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.TrackVisitor.onGroup

- Kind: method
- Signature: (self, storage, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.TrackVisitor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "storage", 
      "values"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/optional_bonuses.py", 
    "first_line": 912, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.TrackVisitor.onOneOf

- Kind: method
- Signature: (self, storage, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.TrackVisitor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "storage", 
      "values"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/optional_bonuses.py", 
    "first_line": 901, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.convertTokens

- Kind: function
- Signature: (token, bonusTokens, convertionData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "token", 
      "bonusTokens", 
      "convertionData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/token_converter_helper.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.convertTokensInBonusData

- Kind: function
- Signature: (event, bonusData, questTokensConvertion, questTokensCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "event", 
      "bonusData", 
      "questTokensConvertion", 
      "questTokensCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/token_converter_helper.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.deepcopy

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "x", 
      "memo", 
      "_nil"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/common/Lib/copy.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.getBonusDataFromOneOfBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "event", 
      "pCur"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/server_events/token_converter_helper.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.round_py2_style_int

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "number"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/math_common.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.viewkeys

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.TokenConvertionData — INHERITS → gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.TokenConvertionData (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.TrackVisitor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.TrackVisitor.onAllOf (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.TrackVisitor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.TrackVisitor.onGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.TrackVisitor — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.TrackVisitor.onOneOf (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.server_events.token_converter_helper.TrackVisitor — INHERITS → optional_bonuses.NodeVisitor (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:33:49Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 5 relationships.
