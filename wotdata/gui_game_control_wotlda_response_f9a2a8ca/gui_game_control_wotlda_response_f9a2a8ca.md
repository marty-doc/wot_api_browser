# gui.game_control.wotlda.response runtime API

- Module: gui.game_control.wotlda.response
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:08Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### gui.game_control.wotlda.response

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "Dict", 
    "LAST_UPDATE_TIMESTAMP", 
    "Optional", 
    "SupportedWotldaLoadoutType", 
    "TYPE_CHECKING", 
    "WotldaResponse", 
    "absolute_import", 
    "httplib"
  ]
}

### gui.game_control.wotlda.response.Dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### gui.game_control.wotlda.response.LAST_UPDATE_TIMESTAMP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.wotlda.response.SupportedWotldaLoadoutType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CREW", 
    "EASY_TANK_EQUIP", 
    "ONSLAUGHT", 
    "RANDOM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.wotlda.response.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.game_control.wotlda.response.WotldaResponse

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "getData", 
    "getLoadoutsByType", 
    "getTimestamp", 
    "hasRequestFailed", 
    "isNotModified", 
    "isServiceUnavailable", 
    "isSuccess", 
    "setException"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.wotlda.response.WotldaResponse.getData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.response.WotldaResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/response.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wotlda.response.WotldaResponse.getLoadoutsByType

- Kind: method
- Signature: (self, loadoutType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.response.WotldaResponse", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "loadoutType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/response.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wotlda.response.WotldaResponse.getTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.response.WotldaResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/response.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wotlda.response.WotldaResponse.hasRequestFailed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.response.WotldaResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/response.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wotlda.response.WotldaResponse.isNotModified

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.response.WotldaResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/response.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wotlda.response.WotldaResponse.isServiceUnavailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.response.WotldaResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/response.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wotlda.response.WotldaResponse.isSuccess

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.response.WotldaResponse", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/response.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wotlda.response.WotldaResponse.setException

- Kind: method
- Signature: (self, exception)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.response.WotldaResponse", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "exception"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/response.py", 
    "first_line": 22, 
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

- gui.game_control.wotlda.response.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.game_control.wotlda.response.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- gui.game_control.wotlda.response.SupportedWotldaLoadoutType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.wotlda.response.WotldaResponse — DECLARES_METHOD → gui.game_control.wotlda.response.WotldaResponse.getData (Runtime class dictionary)
- gui.game_control.wotlda.response.WotldaResponse — DECLARES_METHOD → gui.game_control.wotlda.response.WotldaResponse.getLoadoutsByType (Runtime class dictionary)
- gui.game_control.wotlda.response.WotldaResponse — DECLARES_METHOD → gui.game_control.wotlda.response.WotldaResponse.getTimestamp (Runtime class dictionary)
- gui.game_control.wotlda.response.WotldaResponse — DECLARES_METHOD → gui.game_control.wotlda.response.WotldaResponse.hasRequestFailed (Runtime class dictionary)
- gui.game_control.wotlda.response.WotldaResponse — DECLARES_METHOD → gui.game_control.wotlda.response.WotldaResponse.isNotModified (Runtime class dictionary)
- gui.game_control.wotlda.response.WotldaResponse — DECLARES_METHOD → gui.game_control.wotlda.response.WotldaResponse.isServiceUnavailable (Runtime class dictionary)
- gui.game_control.wotlda.response.WotldaResponse — DECLARES_METHOD → gui.game_control.wotlda.response.WotldaResponse.isSuccess (Runtime class dictionary)
- gui.game_control.wotlda.response.WotldaResponse — DECLARES_METHOD → gui.game_control.wotlda.response.WotldaResponse.setException (Runtime class dictionary)
- gui.game_control.wotlda.response.WotldaResponse — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wotlda.response — IMPORTS → http.client (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:08Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 13 relationships.
