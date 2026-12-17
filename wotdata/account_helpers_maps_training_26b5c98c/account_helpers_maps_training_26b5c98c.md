# account_helpers.maps_training runtime API

- Module: account_helpers.maps_training
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:46:14Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### account_helpers.maps_training

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "AccountCommands", 
    "DEFAULT_PROGRESS_VALUE", 
    "Event", 
    "MAX_SCENARIO_PROGRESS", 
    "MT_PDATA_KEY", 
    "MapsTraining", 
    "VEHICLE_TYPE", 
    "absolute_import", 
    "extractScenarioProgress", 
    "partial", 
    "synchronizeDicts"
  ]
}

### account_helpers.maps_training.DEFAULT_PROGRESS_VALUE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### account_helpers.maps_training.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### account_helpers.maps_training.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.maps_training.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.maps_training.MAX_SCENARIO_PROGRESS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### account_helpers.maps_training.MT_PDATA_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### account_helpers.maps_training.MapsTraining

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_MapsTraining__getResult", 
    "_MapsTraining__onGetCacheResponse", 
    "getCache", 
    "getGeometryData", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "setAccount", 
    "synchronize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.maps_training.MapsTraining._MapsTraining__getResult

- Kind: method
- Signature: (self, progress, vehType, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.maps_training.MapsTraining", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "progress", 
      "vehType", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/maps_training.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.maps_training.MapsTraining._MapsTraining__onGetCacheResponse

- Kind: method
- Signature: (self, callback, resultID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.maps_training.MapsTraining", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "callback", 
      "resultID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/maps_training.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.maps_training.MapsTraining.getCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.maps_training.MapsTraining", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/account_helpers/maps_training.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.maps_training.MapsTraining.getGeometryData

- Kind: method
- Signature: (self, geometryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.maps_training.MapsTraining", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "geometryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/maps_training.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.maps_training.MapsTraining.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.maps_training.MapsTraining", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/maps_training.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.maps_training.MapsTraining.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.maps_training.MapsTraining", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/maps_training.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.maps_training.MapsTraining.setAccount

- Kind: method
- Signature: (self, account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.maps_training.MapsTraining", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "account"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/maps_training.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.maps_training.MapsTraining.synchronize

- Kind: method
- Signature: (self, isFullSync, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.maps_training.MapsTraining", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isFullSync", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/account_helpers/maps_training.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.maps_training.VEHICLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL_TEAMS", 
    "ALL_TYPES", 
    "HEAVY", 
    "MEDIUM", 
    "OFFSET", 
    "TEAM1", 
    "TEAM2"
  ], 
  "bases": []
}

### account_helpers.maps_training.extractScenarioProgress

- Kind: function
- Signature: (progress, team, veh_type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "progress", 
      "team", 
      "veh_type"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/maps_training_common/helpers.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### account_helpers.maps_training.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.maps_training.synchronizeDicts

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "diff", 
      "cache", 
      "parentKey", 
      "changeList", 
      "defaultCacheType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "<default:__builtin__.type>"
    ], 
    "filename": "scripts/client_common/shared_utils/account_helpers/diff_utils.py", 
    "first_line": 18, 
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

- account_helpers.maps_training.Event — DECLARES_METHOD → account_helpers.maps_training.Event.clear (Runtime class dictionary)
- account_helpers.maps_training.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- account_helpers.maps_training.MapsTraining — DECLARES_METHOD → account_helpers.maps_training.MapsTraining._MapsTraining__getResult (Runtime class dictionary)
- account_helpers.maps_training.MapsTraining — DECLARES_METHOD → account_helpers.maps_training.MapsTraining._MapsTraining__onGetCacheResponse (Runtime class dictionary)
- account_helpers.maps_training.MapsTraining — DECLARES_METHOD → account_helpers.maps_training.MapsTraining.getCache (Runtime class dictionary)
- account_helpers.maps_training.MapsTraining — DECLARES_METHOD → account_helpers.maps_training.MapsTraining.getGeometryData (Runtime class dictionary)
- account_helpers.maps_training.MapsTraining — DECLARES_METHOD → account_helpers.maps_training.MapsTraining.onAccountBecomeNonPlayer (Runtime class dictionary)
- account_helpers.maps_training.MapsTraining — DECLARES_METHOD → account_helpers.maps_training.MapsTraining.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.maps_training.MapsTraining — DECLARES_METHOD → account_helpers.maps_training.MapsTraining.setAccount (Runtime class dictionary)
- account_helpers.maps_training.MapsTraining — DECLARES_METHOD → account_helpers.maps_training.MapsTraining.synchronize (Runtime class dictionary)
- account_helpers.maps_training.MapsTraining — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.maps_training.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.maps_training — IMPORTS → AccountCommands (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:46:14Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 13 relationships.
