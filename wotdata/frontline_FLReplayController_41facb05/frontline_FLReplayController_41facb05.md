# frontline.FLReplayController runtime API

- Module: frontline.FLReplayController
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:01:00Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### frontline.FLReplayController

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BattleReplay", 
    "FLReplayController", 
    "absolute_import"
  ]
}

### frontline.FLReplayController.FLReplayController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "delDataCallback", 
    "serializeCallbackData", 
    "setDataCallback"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### frontline.FLReplayController.FLReplayController.delDataCallback

- Kind: method
- Signature: (eventName, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.FLReplayController.FLReplayController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "eventName", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/FLReplayController.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.FLReplayController.FLReplayController.serializeCallbackData

- Kind: method
- Signature: (eventName, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.FLReplayController.FLReplayController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "eventName", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/FLReplayController.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### frontline.FLReplayController.FLReplayController.setDataCallback

- Kind: method
- Signature: (eventName, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "frontline.FLReplayController.FLReplayController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "eventName", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "frontline/scripts/client/frontline/FLReplayController.py", 
    "first_line": 12, 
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

- frontline.FLReplayController.FLReplayController — DECLARES_METHOD → frontline.FLReplayController.FLReplayController.delDataCallback (Runtime class dictionary)
- frontline.FLReplayController.FLReplayController — DECLARES_METHOD → frontline.FLReplayController.FLReplayController.serializeCallbackData (Runtime class dictionary)
- frontline.FLReplayController.FLReplayController — DECLARES_METHOD → frontline.FLReplayController.FLReplayController.setDataCallback (Runtime class dictionary)
- frontline.FLReplayController.FLReplayController — INHERITS → __builtin__.object (Runtime class __bases__)
- frontline.FLReplayController — IMPORTS → BattleReplay (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:01:00Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 5 relationships.
