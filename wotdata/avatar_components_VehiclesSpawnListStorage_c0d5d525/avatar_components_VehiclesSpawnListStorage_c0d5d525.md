# avatar_components.VehiclesSpawnListStorage runtime API

- Module: avatar_components.VehiclesSpawnListStorage
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:47Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### avatar_components.VehiclesSpawnListStorage

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "Event", 
    "VehiclesSpawnListStorage", 
    "_logger", 
    "absolute_import", 
    "convertTuplesToVehicleSpawnData", 
    "logging", 
    "pickle"
  ]
}

### avatar_components.VehiclesSpawnListStorage.Event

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

### avatar_components.VehiclesSpawnListStorage.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.VehiclesSpawnListStorage.Event", 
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

### avatar_components.VehiclesSpawnListStorage.VehiclesSpawnListStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "handleKey", 
    "onBecomeNonPlayer", 
    "onBecomePlayer", 
    "updateSpawnList"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### avatar_components.VehiclesSpawnListStorage.VehiclesSpawnListStorage.handleKey

- Kind: method
- Signature: (self, isDown, key, mods)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.VehiclesSpawnListStorage.VehiclesSpawnListStorage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "isDown", 
      "key", 
      "mods"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/VehiclesSpawnListStorage.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.VehiclesSpawnListStorage.VehiclesSpawnListStorage.onBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.VehiclesSpawnListStorage.VehiclesSpawnListStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/VehiclesSpawnListStorage.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.VehiclesSpawnListStorage.VehiclesSpawnListStorage.onBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.VehiclesSpawnListStorage.VehiclesSpawnListStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/VehiclesSpawnListStorage.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.VehiclesSpawnListStorage.VehiclesSpawnListStorage.updateSpawnList

- Kind: method
- Signature: (self, spawnListData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "avatar_components.VehiclesSpawnListStorage.VehiclesSpawnListStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spawnListData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/avatar_components/VehiclesSpawnListStorage.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### avatar_components.VehiclesSpawnListStorage._logger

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

### avatar_components.VehiclesSpawnListStorage.convertTuplesToVehicleSpawnData

- Kind: function
- Signature: (tuples)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tuples"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/VehiclesSpawnListStorageCommon.py", 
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

- avatar_components.VehiclesSpawnListStorage.Event — DECLARES_METHOD → avatar_components.VehiclesSpawnListStorage.Event.clear (Runtime class dictionary)
- avatar_components.VehiclesSpawnListStorage.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- avatar_components.VehiclesSpawnListStorage.VehiclesSpawnListStorage — DECLARES_METHOD → avatar_components.VehiclesSpawnListStorage.VehiclesSpawnListStorage.handleKey (Runtime class dictionary)
- avatar_components.VehiclesSpawnListStorage.VehiclesSpawnListStorage — DECLARES_METHOD → avatar_components.VehiclesSpawnListStorage.VehiclesSpawnListStorage.onBecomeNonPlayer (Runtime class dictionary)
- avatar_components.VehiclesSpawnListStorage.VehiclesSpawnListStorage — DECLARES_METHOD → avatar_components.VehiclesSpawnListStorage.VehiclesSpawnListStorage.onBecomePlayer (Runtime class dictionary)
- avatar_components.VehiclesSpawnListStorage.VehiclesSpawnListStorage — DECLARES_METHOD → avatar_components.VehiclesSpawnListStorage.VehiclesSpawnListStorage.updateSpawnList (Runtime class dictionary)
- avatar_components.VehiclesSpawnListStorage.VehiclesSpawnListStorage — INHERITS → __builtin__.object (Runtime class __bases__)
- avatar_components.VehiclesSpawnListStorage — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- avatar_components.VehiclesSpawnListStorage — IMPORTS → future.moves.pickle (Runtime module namespace reference)
- avatar_components.VehiclesSpawnListStorage — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:47Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 10 relationships.
