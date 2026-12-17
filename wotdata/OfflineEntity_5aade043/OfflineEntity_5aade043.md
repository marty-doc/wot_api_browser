# OfflineEntity runtime API

- Module: OfflineEntity
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:08:54Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### OfflineEntity

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BigWorld", 
    "OfflineEntity", 
    "absolute_import"
  ]
}

### OfflineEntity.OfflineEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "handleKeyEvent", 
    "inputHandler", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "prerequisites"
  ], 
  "bases": [
    "BigWorld.Entity"
  ]
}

### OfflineEntity.OfflineEntity.handleKeyEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OfflineEntity.OfflineEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/OfflineEntity.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OfflineEntity.OfflineEntity.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OfflineEntity.OfflineEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prereqs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/OfflineEntity.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OfflineEntity.OfflineEntity.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OfflineEntity.OfflineEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/OfflineEntity.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OfflineEntity.OfflineEntity.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OfflineEntity.OfflineEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/OfflineEntity.py", 
    "first_line": 14, 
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

- OfflineEntity.OfflineEntity — DECLARES_METHOD → OfflineEntity.OfflineEntity.handleKeyEvent (Runtime class dictionary)
- OfflineEntity.OfflineEntity — DECLARES_METHOD → OfflineEntity.OfflineEntity.onEnterWorld (Runtime class dictionary)
- OfflineEntity.OfflineEntity — DECLARES_METHOD → OfflineEntity.OfflineEntity.onLeaveWorld (Runtime class dictionary)
- OfflineEntity.OfflineEntity — DECLARES_METHOD → OfflineEntity.OfflineEntity.prerequisites (Runtime class dictionary)
- OfflineEntity.OfflineEntity — INHERITS → BigWorld.Entity (Runtime class __bases__)
- OfflineEntity — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:08:54Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 6 relationships.
