# NetworkEntity runtime API

- Module: NetworkEntity
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:08:23Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### NetworkEntity

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "LOG_DEBUG_DEV", 
    "NetworkEntity", 
    "absolute_import"
  ]
}

### NetworkEntity.LOG_DEBUG_DEV

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### NetworkEntity.NetworkEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_NetworkEntity__processAddComponent", 
    "_NetworkEntity__processRemoveComponent", 
    "gameObject", 
    "ignoreEntityGOSync", 
    "isConnected", 
    "onDynamicComponentCreated", 
    "onDynamicComponentDestroyed", 
    "onEnterWorld", 
    "onLeaveWorld"
  ], 
  "bases": [
    "BigWorld.Entity"
  ]
}

### NetworkEntity.NetworkEntity._NetworkEntity__processAddComponent

- Kind: method
- Signature: (go, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkEntity.NetworkEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "go", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/NetworkEntity.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### NetworkEntity.NetworkEntity._NetworkEntity__processRemoveComponent

- Kind: method
- Signature: (go, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkEntity.NetworkEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "go", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/NetworkEntity.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### NetworkEntity.NetworkEntity.gameObject

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "NetworkEntity.NetworkEntity"
}

### NetworkEntity.NetworkEntity.isConnected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "NetworkEntity.NetworkEntity"
}

### NetworkEntity.NetworkEntity.onDynamicComponentCreated

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkEntity.NetworkEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/NetworkEntity.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### NetworkEntity.NetworkEntity.onDynamicComponentDestroyed

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkEntity.NetworkEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/NetworkEntity.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### NetworkEntity.NetworkEntity.onEnterWorld

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkEntity.NetworkEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/NetworkEntity.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### NetworkEntity.NetworkEntity.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "NetworkEntity.NetworkEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/NetworkEntity.py", 
    "first_line": 24, 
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

- NetworkEntity.NetworkEntity — DECLARES_METHOD → NetworkEntity.NetworkEntity._NetworkEntity__processAddComponent (Runtime class dictionary)
- NetworkEntity.NetworkEntity — DECLARES_METHOD → NetworkEntity.NetworkEntity._NetworkEntity__processRemoveComponent (Runtime class dictionary)
- NetworkEntity.NetworkEntity — DECLARES_METHOD → NetworkEntity.NetworkEntity.onDynamicComponentCreated (Runtime class dictionary)
- NetworkEntity.NetworkEntity — DECLARES_METHOD → NetworkEntity.NetworkEntity.onDynamicComponentDestroyed (Runtime class dictionary)
- NetworkEntity.NetworkEntity — DECLARES_METHOD → NetworkEntity.NetworkEntity.onEnterWorld (Runtime class dictionary)
- NetworkEntity.NetworkEntity — DECLARES_METHOD → NetworkEntity.NetworkEntity.onLeaveWorld (Runtime class dictionary)
- NetworkEntity.NetworkEntity — DECLARES_PROPERTY → NetworkEntity.NetworkEntity.gameObject (Runtime property descriptor)
- NetworkEntity.NetworkEntity — DECLARES_PROPERTY → NetworkEntity.NetworkEntity.isConnected (Runtime property descriptor)
- NetworkEntity.NetworkEntity — INHERITS → BigWorld.Entity (Runtime class __bases__)
- NetworkEntity — IMPORTS → BigWorld (Runtime module namespace reference)
- NetworkEntity — IMPORTS → CGF (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:08:23Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 11 relationships.
