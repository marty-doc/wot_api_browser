# DogTagComponent runtime API

- Module: DogTagComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:10Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### DogTagComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BigWorld", 
    "DogTagComponent", 
    "_logger", 
    "absolute_import", 
    "logging"
  ]
}

### DogTagComponent.DogTagComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_isObserving", 
    "setSlice_victimsDogTags", 
    "set_killerDogTag"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### DogTagComponent.DogTagComponent._isObserving

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DogTagComponent.DogTagComponent", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DogTagComponent.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DogTagComponent.DogTagComponent.setSlice_victimsDogTags

- Kind: method
- Signature: (self, changePath, oldValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DogTagComponent.DogTagComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "changePath", 
      "oldValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DogTagComponent.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DogTagComponent.DogTagComponent.set_killerDogTag

- Kind: method
- Signature: (self, old)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DogTagComponent.DogTagComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "old"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DogTagComponent.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DogTagComponent._logger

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

- DogTagComponent.DogTagComponent — DECLARES_METHOD → DogTagComponent.DogTagComponent._isObserving (Runtime class dictionary)
- DogTagComponent.DogTagComponent — DECLARES_METHOD → DogTagComponent.DogTagComponent.setSlice_victimsDogTags (Runtime class dictionary)
- DogTagComponent.DogTagComponent — DECLARES_METHOD → DogTagComponent.DogTagComponent.set_killerDogTag (Runtime class dictionary)
- DogTagComponent.DogTagComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- DogTagComponent — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- DogTagComponent — IMPORTS → BigWorld (Runtime module namespace reference)
- DogTagComponent — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:10Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 7 relationships.
