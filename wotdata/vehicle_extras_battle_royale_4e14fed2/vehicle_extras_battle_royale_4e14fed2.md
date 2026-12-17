# vehicle_extras_battle_royale runtime API

- Module: vehicle_extras_battle_royale
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:13Z
- Symbols: 17
- Resources: 0

## Runtime symbols

### vehicle_extras_battle_royale

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "AfterburningBattleRoyale", 
    "EntityExtra", 
    "absolute_import"
  ]
}

### vehicle_extras_battle_royale.AfterburningBattleRoyale

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_cleanup", 
    "_start"
  ], 
  "bases": [
    "helpers.EntityExtra.EntityExtra"
  ]
}

### vehicle_extras_battle_royale.AfterburningBattleRoyale._cleanup

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras_battle_royale.AfterburningBattleRoyale", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/vehicle_extras_battle_royale.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras_battle_royale.AfterburningBattleRoyale._start

- Kind: method
- Signature: (self, data, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras_battle_royale.AfterburningBattleRoyale", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "data", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/vehicle_extras_battle_royale.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras_battle_royale.EntityExtra

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_cleanup", 
    "_newData", 
    "_raiseWrongConfig", 
    "_readConfig", 
    "_start", 
    "_update", 
    "index", 
    "isRunningFor", 
    "name", 
    "prerequisites", 
    "startFor", 
    "stop", 
    "stopFor", 
    "updateFor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_extras_battle_royale.EntityExtra._cleanup

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras_battle_royale.EntityExtra", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EntityExtra.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras_battle_royale.EntityExtra._newData

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras_battle_royale.EntityExtra", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EntityExtra.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras_battle_royale.EntityExtra._raiseWrongConfig

- Kind: method
- Signature: (self, paramName, containerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras_battle_royale.EntityExtra", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "paramName", 
      "containerName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EntityExtra.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras_battle_royale.EntityExtra._readConfig

- Kind: method
- Signature: (self, dataSection, containerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras_battle_royale.EntityExtra", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "dataSection", 
      "containerName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EntityExtra.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras_battle_royale.EntityExtra._start

- Kind: method
- Signature: (self, data, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras_battle_royale.EntityExtra", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "data", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EntityExtra.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras_battle_royale.EntityExtra._update

- Kind: method
- Signature: (self, data, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras_battle_royale.EntityExtra", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "data", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EntityExtra.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras_battle_royale.EntityExtra.isRunningFor

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras_battle_royale.EntityExtra", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EntityExtra.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras_battle_royale.EntityExtra.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras_battle_royale.EntityExtra", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EntityExtra.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras_battle_royale.EntityExtra.startFor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras_battle_royale.EntityExtra", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/helpers/EntityExtra.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras_battle_royale.EntityExtra.stop

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras_battle_royale.EntityExtra", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EntityExtra.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras_battle_royale.EntityExtra.stopFor

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras_battle_royale.EntityExtra", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "entity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EntityExtra.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicle_extras_battle_royale.EntityExtra.updateFor

- Kind: method
- Signature: (self, entity, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_extras_battle_royale.EntityExtra", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/EntityExtra.py", 
    "first_line": 111, 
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

- vehicle_extras_battle_royale.AfterburningBattleRoyale — DECLARES_METHOD → vehicle_extras_battle_royale.AfterburningBattleRoyale._cleanup (Runtime class dictionary)
- vehicle_extras_battle_royale.AfterburningBattleRoyale — DECLARES_METHOD → vehicle_extras_battle_royale.AfterburningBattleRoyale._start (Runtime class dictionary)
- vehicle_extras_battle_royale.AfterburningBattleRoyale — INHERITS → helpers.EntityExtra.EntityExtra (Runtime class __bases__)
- vehicle_extras_battle_royale.EntityExtra — DECLARES_METHOD → vehicle_extras_battle_royale.EntityExtra._cleanup (Runtime class dictionary)
- vehicle_extras_battle_royale.EntityExtra — DECLARES_METHOD → vehicle_extras_battle_royale.EntityExtra._newData (Runtime class dictionary)
- vehicle_extras_battle_royale.EntityExtra — DECLARES_METHOD → vehicle_extras_battle_royale.EntityExtra._raiseWrongConfig (Runtime class dictionary)
- vehicle_extras_battle_royale.EntityExtra — DECLARES_METHOD → vehicle_extras_battle_royale.EntityExtra._readConfig (Runtime class dictionary)
- vehicle_extras_battle_royale.EntityExtra — DECLARES_METHOD → vehicle_extras_battle_royale.EntityExtra._start (Runtime class dictionary)
- vehicle_extras_battle_royale.EntityExtra — DECLARES_METHOD → vehicle_extras_battle_royale.EntityExtra._update (Runtime class dictionary)
- vehicle_extras_battle_royale.EntityExtra — DECLARES_METHOD → vehicle_extras_battle_royale.EntityExtra.isRunningFor (Runtime class dictionary)
- vehicle_extras_battle_royale.EntityExtra — DECLARES_METHOD → vehicle_extras_battle_royale.EntityExtra.prerequisites (Runtime class dictionary)
- vehicle_extras_battle_royale.EntityExtra — DECLARES_METHOD → vehicle_extras_battle_royale.EntityExtra.startFor (Runtime class dictionary)
- vehicle_extras_battle_royale.EntityExtra — DECLARES_METHOD → vehicle_extras_battle_royale.EntityExtra.stop (Runtime class dictionary)
- vehicle_extras_battle_royale.EntityExtra — DECLARES_METHOD → vehicle_extras_battle_royale.EntityExtra.stopFor (Runtime class dictionary)
- vehicle_extras_battle_royale.EntityExtra — DECLARES_METHOD → vehicle_extras_battle_royale.EntityExtra.updateFor (Runtime class dictionary)
- vehicle_extras_battle_royale.EntityExtra — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:13Z | runtime_introspection | Read-only REPL inventory: 17 symbols and 16 relationships.
