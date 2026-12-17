# gui.wgnc.common runtime API

- Module: gui.wgnc.common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:49:40Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### gui.wgnc.common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "WebHandlersContainer", 
    "_logger", 
    "logging", 
    "typing"
  ]
}

### gui.wgnc.common.WebHandlersContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_webHandlers", 
    "addWebHandler", 
    "getWebHandler", 
    "removeWebHandler"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.wgnc.common.WebHandlersContainer.addWebHandler

- Kind: method
- Signature: (cls, name, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.common.WebHandlersContainer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "name", 
      "handler"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/common.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.common.WebHandlersContainer.getWebHandler

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.common.WebHandlersContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/common.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.common.WebHandlersContainer.removeWebHandler

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.wgnc.common.WebHandlersContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/wgnc/common.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.wgnc.common._logger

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.wgnc.common.WebHandlersContainer — DECLARES_METHOD → gui.wgnc.common.WebHandlersContainer.addWebHandler (Runtime class dictionary)
- gui.wgnc.common.WebHandlersContainer — DECLARES_METHOD → gui.wgnc.common.WebHandlersContainer.getWebHandler (Runtime class dictionary)
- gui.wgnc.common.WebHandlersContainer — DECLARES_METHOD → gui.wgnc.common.WebHandlersContainer.removeWebHandler (Runtime class dictionary)
- gui.wgnc.common.WebHandlersContainer — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.wgnc.common — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.wgnc.common — IMPORTS → logging (Runtime module namespace reference)
- gui.wgnc.common — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:49:40Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 7 relationships.
