# helpers.EntityExtra runtime API

- Module: helpers.EntityExtra
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:17Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### helpers.EntityExtra

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "EntityExtra", 
    "LOG_CURRENT_EXCEPTION", 
    "SoftException", 
    "absolute_import"
  ]
}

### helpers.EntityExtra.EntityExtra

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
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

### helpers.EntityExtra.EntityExtra._cleanup

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EntityExtra.EntityExtra"
}

### helpers.EntityExtra.EntityExtra._newData

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EntityExtra.EntityExtra"
}

### helpers.EntityExtra.EntityExtra._raiseWrongConfig

- Kind: method
- Signature: (self, paramName, containerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EntityExtra.EntityExtra"
}

### helpers.EntityExtra.EntityExtra._readConfig

- Kind: method
- Signature: (self, dataSection, containerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EntityExtra.EntityExtra"
}

### helpers.EntityExtra.EntityExtra._start

- Kind: method
- Signature: (self, data, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EntityExtra.EntityExtra"
}

### helpers.EntityExtra.EntityExtra._update

- Kind: method
- Signature: (self, data, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EntityExtra.EntityExtra"
}

### helpers.EntityExtra.EntityExtra.isRunningFor

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EntityExtra.EntityExtra"
}

### helpers.EntityExtra.EntityExtra.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EntityExtra.EntityExtra"
}

### helpers.EntityExtra.EntityExtra.startFor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EntityExtra.EntityExtra"
}

### helpers.EntityExtra.EntityExtra.stop

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EntityExtra.EntityExtra"
}

### helpers.EntityExtra.EntityExtra.stopFor

- Kind: method
- Signature: (self, entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EntityExtra.EntityExtra"
}

### helpers.EntityExtra.EntityExtra.updateFor

- Kind: method
- Signature: (self, entity, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.EntityExtra.EntityExtra"
}

### helpers.EntityExtra.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.EntityExtra.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- helpers.EntityExtra.EntityExtra — DECLARES_METHOD → helpers.EntityExtra.EntityExtra._cleanup (Runtime class dictionary)
- helpers.EntityExtra.EntityExtra — DECLARES_METHOD → helpers.EntityExtra.EntityExtra._newData (Runtime class dictionary)
- helpers.EntityExtra.EntityExtra — DECLARES_METHOD → helpers.EntityExtra.EntityExtra._raiseWrongConfig (Runtime class dictionary)
- helpers.EntityExtra.EntityExtra — DECLARES_METHOD → helpers.EntityExtra.EntityExtra._readConfig (Runtime class dictionary)
- helpers.EntityExtra.EntityExtra — DECLARES_METHOD → helpers.EntityExtra.EntityExtra._start (Runtime class dictionary)
- helpers.EntityExtra.EntityExtra — DECLARES_METHOD → helpers.EntityExtra.EntityExtra._update (Runtime class dictionary)
- helpers.EntityExtra.EntityExtra — DECLARES_METHOD → helpers.EntityExtra.EntityExtra.isRunningFor (Runtime class dictionary)
- helpers.EntityExtra.EntityExtra — DECLARES_METHOD → helpers.EntityExtra.EntityExtra.prerequisites (Runtime class dictionary)
- helpers.EntityExtra.EntityExtra — DECLARES_METHOD → helpers.EntityExtra.EntityExtra.startFor (Runtime class dictionary)
- helpers.EntityExtra.EntityExtra — DECLARES_METHOD → helpers.EntityExtra.EntityExtra.stop (Runtime class dictionary)
- helpers.EntityExtra.EntityExtra — DECLARES_METHOD → helpers.EntityExtra.EntityExtra.stopFor (Runtime class dictionary)
- helpers.EntityExtra.EntityExtra — DECLARES_METHOD → helpers.EntityExtra.EntityExtra.updateFor (Runtime class dictionary)
- helpers.EntityExtra.EntityExtra — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.EntityExtra.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:31:17Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 14 relationships.
