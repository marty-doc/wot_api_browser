# gui.game_loading.resources.local.base runtime API

- Module: gui.game_loading.resources.local.base
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:14Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### gui.game_loading.resources.local.base

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BaseResources", 
    "LocalResources", 
    "itertools", 
    "typing"
  ]
}

### gui.game_loading.resources.local.base.BaseResources

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "destroy", 
    "get", 
    "onConnected", 
    "onDisconnected", 
    "reset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_loading.resources.local.base.BaseResources.destroy

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.local.base.BaseResources", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/base.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_loading.resources.local.base.BaseResources.get

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.local.base.BaseResources", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/base.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_loading.resources.local.base.BaseResources.onConnected

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.local.base.BaseResources", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/base.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_loading.resources.local.base.BaseResources.onDisconnected

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.local.base.BaseResources", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/base.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_loading.resources.local.base.BaseResources.reset

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.local.base.BaseResources", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/base.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_loading.resources.local.base.LocalResources

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_createIterator", 
    "_cycle", 
    "_iterator", 
    "_source", 
    "destroy", 
    "get", 
    "reset"
  ], 
  "bases": [
    "gui.game_loading.resources.base.BaseResources"
  ]
}

### gui.game_loading.resources.local.base.LocalResources._createIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.local.base.LocalResources", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/local/base.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.resources.local.base.LocalResources.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.local.base.LocalResources", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/local/base.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.resources.local.base.LocalResources.get

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.local.base.LocalResources", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/local/base.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.resources.local.base.LocalResources.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.local.base.LocalResources", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/resources/local/base.py", 
    "first_line": 30, 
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

- gui.game_loading.resources.local.base.BaseResources — DECLARES_METHOD → gui.game_loading.resources.local.base.BaseResources.destroy (Runtime class dictionary)
- gui.game_loading.resources.local.base.BaseResources — DECLARES_METHOD → gui.game_loading.resources.local.base.BaseResources.get (Runtime class dictionary)
- gui.game_loading.resources.local.base.BaseResources — DECLARES_METHOD → gui.game_loading.resources.local.base.BaseResources.onConnected (Runtime class dictionary)
- gui.game_loading.resources.local.base.BaseResources — DECLARES_METHOD → gui.game_loading.resources.local.base.BaseResources.onDisconnected (Runtime class dictionary)
- gui.game_loading.resources.local.base.BaseResources — DECLARES_METHOD → gui.game_loading.resources.local.base.BaseResources.reset (Runtime class dictionary)
- gui.game_loading.resources.local.base.BaseResources — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_loading.resources.local.base.LocalResources — DECLARES_METHOD → gui.game_loading.resources.local.base.LocalResources._createIterator (Runtime class dictionary)
- gui.game_loading.resources.local.base.LocalResources — DECLARES_METHOD → gui.game_loading.resources.local.base.LocalResources.destroy (Runtime class dictionary)
- gui.game_loading.resources.local.base.LocalResources — DECLARES_METHOD → gui.game_loading.resources.local.base.LocalResources.get (Runtime class dictionary)
- gui.game_loading.resources.local.base.LocalResources — DECLARES_METHOD → gui.game_loading.resources.local.base.LocalResources.reset (Runtime class dictionary)
- gui.game_loading.resources.local.base.LocalResources — INHERITS → gui.game_loading.resources.base.BaseResources (Runtime class __bases__)
- gui.game_loading.resources.local.base — IMPORTS → itertools (Runtime module namespace reference)
- gui.game_loading.resources.local.base — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:14Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 13 relationships.
