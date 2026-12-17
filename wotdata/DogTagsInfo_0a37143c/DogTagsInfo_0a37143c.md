# DogTagsInfo runtime API

- Module: DogTagsInfo
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:10Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### DogTagsInfo

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BigWorld", 
    "DogTagsInfo", 
    "Event", 
    "absolute_import", 
    "typing"
  ]
}

### DogTagsInfo.DogTagsInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "onLeaveWorld", 
    "setSlice_usedDogTagsComponents"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### DogTagsInfo.DogTagsInfo.onLeaveWorld

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DogTagsInfo.DogTagsInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/DogTagsInfo.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### DogTagsInfo.DogTagsInfo.setSlice_usedDogTagsComponents

- Kind: method
- Signature: (self, changePath, oldValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DogTagsInfo.DogTagsInfo", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "changePath", 
      "oldValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DogTagsInfo.py", 
    "first_line": 22, 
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

- DogTagsInfo.DogTagsInfo — DECLARES_METHOD → DogTagsInfo.DogTagsInfo.onLeaveWorld (Runtime class dictionary)
- DogTagsInfo.DogTagsInfo — DECLARES_METHOD → DogTagsInfo.DogTagsInfo.setSlice_usedDogTagsComponents (Runtime class dictionary)
- DogTagsInfo.DogTagsInfo — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- DogTagsInfo — IMPORTS → BigWorld (Runtime module namespace reference)
- DogTagsInfo — IMPORTS → Event (Runtime module namespace reference)
- DogTagsInfo — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:10Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 6 relationships.
