# gui.game_loading.resources.base runtime API

- Module: gui.game_loading.resources.base
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:10Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### gui.game_loading.resources.base

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BaseResources", 
    "_logger", 
    "loggers", 
    "typing"
  ]
}

### gui.game_loading.resources.base.BaseResources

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

### gui.game_loading.resources.base.BaseResources.destroy

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.base.BaseResources", 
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

### gui.game_loading.resources.base.BaseResources.get

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.base.BaseResources", 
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

### gui.game_loading.resources.base.BaseResources.onConnected

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.base.BaseResources", 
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

### gui.game_loading.resources.base.BaseResources.onDisconnected

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.base.BaseResources", 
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

### gui.game_loading.resources.base.BaseResources.reset

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_loading.resources.base.BaseResources", 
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

### gui.game_loading.resources.base._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.game_loading.resources.base.BaseResources — DECLARES_METHOD → gui.game_loading.resources.base.BaseResources.destroy (Runtime class dictionary)
- gui.game_loading.resources.base.BaseResources — DECLARES_METHOD → gui.game_loading.resources.base.BaseResources.get (Runtime class dictionary)
- gui.game_loading.resources.base.BaseResources — DECLARES_METHOD → gui.game_loading.resources.base.BaseResources.onConnected (Runtime class dictionary)
- gui.game_loading.resources.base.BaseResources — DECLARES_METHOD → gui.game_loading.resources.base.BaseResources.onDisconnected (Runtime class dictionary)
- gui.game_loading.resources.base.BaseResources — DECLARES_METHOD → gui.game_loading.resources.base.BaseResources.reset (Runtime class dictionary)
- gui.game_loading.resources.base.BaseResources — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_loading.resources.base — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_loading.resources.base — IMPORTS → gui.game_loading.loggers (Runtime module namespace reference)
- gui.game_loading.resources.base — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:10Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 9 relationships.
