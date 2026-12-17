# gui.game_loading.common runtime API

- Module: gui.game_loading.common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:08Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### gui.game_loading.common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_logger", 
    "deleteFile", 
    "json", 
    "loadDictFromJsonFile", 
    "logging", 
    "os", 
    "saveDictToJsonFile", 
    "typing"
  ]
}

### gui.game_loading.common._logger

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

### gui.game_loading.common.deleteFile

- Kind: function
- Signature: (filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "filePath"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/common.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.common.loadDictFromJsonFile

- Kind: function
- Signature: (filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "filePath"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/common.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_loading.common.saveDictToJsonFile

- Kind: function
- Signature: (filePath, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "filePath", 
      "data"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_loading/common.py", 
    "first_line": 33, 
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

- gui.game_loading.common — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_loading.common — IMPORTS → json (Runtime module namespace reference)
- gui.game_loading.common — IMPORTS → logging (Runtime module namespace reference)
- gui.game_loading.common — IMPORTS → os (Runtime module namespace reference)
- gui.game_loading.common — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:08Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 5 relationships.
