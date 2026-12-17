# helpers.web.storage runtime API

- Module: helpers.web.storage
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:51:06Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### helpers.web.storage

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "IStorage"
  ]
}

### helpers.web.storage.IStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "add", 
    "close", 
    "getAll", 
    "isStored", 
    "remove"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.web.storage.IStorage.add

- Kind: method
- Signature: (self, name, data, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.web.storage.IStorage", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "data", 
      "callback"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/helpers/web/storage.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.web.storage.IStorage.close

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.web.storage.IStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/helpers/web/storage.py", 
    "first_line": 5, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.web.storage.IStorage.getAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.web.storage.IStorage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/helpers/web/storage.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.web.storage.IStorage.isStored

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.web.storage.IStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/helpers/web/storage.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.web.storage.IStorage.remove

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.web.storage.IStorage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/helpers/web/storage.py", 
    "first_line": 11, 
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

- helpers.web.storage.IStorage — DECLARES_METHOD → helpers.web.storage.IStorage.add (Runtime class dictionary)
- helpers.web.storage.IStorage — DECLARES_METHOD → helpers.web.storage.IStorage.close (Runtime class dictionary)
- helpers.web.storage.IStorage — DECLARES_METHOD → helpers.web.storage.IStorage.getAll (Runtime class dictionary)
- helpers.web.storage.IStorage — DECLARES_METHOD → helpers.web.storage.IStorage.isStored (Runtime class dictionary)
- helpers.web.storage.IStorage — DECLARES_METHOD → helpers.web.storage.IStorage.remove (Runtime class dictionary)
- helpers.web.storage.IStorage — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:51:06Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.
