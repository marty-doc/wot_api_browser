# gui.impl.lobby.user_missions.hangar_widget.providers runtime API

- Module: gui.impl.lobby.user_missions.hangar_widget.providers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:24:12Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### gui.impl.lobby.user_missions.hangar_widget.providers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CONST_CONTAINER", 
    "ConfigKeys", 
    "absolute_import", 
    "quest_providers", 
    "user_mission_item"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER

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

### gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER", 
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

### gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER", 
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

### gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER", 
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

### gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER", 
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

### gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER", 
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

### gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER", 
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

### gui.impl.lobby.user_missions.hangar_widget.providers.ConfigKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "PREMIUM_DAILY", 
    "REGULAR_DAILY", 
    "WEEKLY"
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

- gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.providers.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.providers.ConfigKeys — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.providers — IMPORTS → gui.impl.lobby.user_missions.hangar_widget.providers.quest_providers (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.providers — IMPORTS → gui.impl.lobby.user_missions.hangar_widget.providers.user_mission_item (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:24:12Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 10 relationships.
