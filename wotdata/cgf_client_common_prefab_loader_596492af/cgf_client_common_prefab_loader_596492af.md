# cgf_client_common.prefab_loader runtime API

- Module: cgf_client_common.prefab_loader
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:51:20Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### cgf_client_common.prefab_loader

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "CGF", 
    "GameObjectHolder", 
    "PrefabLoader", 
    "absolute_import", 
    "typing"
  ]
}

### cgf_client_common.prefab_loader.GameObjectHolder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_destroy", 
    "_reset", 
    "gameObject", 
    "spaceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_client_common.prefab_loader.GameObjectHolder._destroy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_client_common.prefab_loader.GameObjectHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/cgf_client_common/game_object_holder.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_client_common.prefab_loader.GameObjectHolder._reset

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_client_common.prefab_loader.GameObjectHolder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/cgf_client_common/game_object_holder.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_client_common.prefab_loader.GameObjectHolder.gameObject

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_client_common.prefab_loader.GameObjectHolder"
}

### cgf_client_common.prefab_loader.GameObjectHolder.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_client_common.prefab_loader.GameObjectHolder"
}

### cgf_client_common.prefab_loader.PrefabLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_PrefabLoader__startPrefabLoad", 
    "_cancelPrefabLoadRequests", 
    "_clearLoadingQueue", 
    "_destroy", 
    "_flushLoadingQueue", 
    "isReady", 
    "loadPrefab"
  ], 
  "bases": [
    "cgf_client_common.game_object_holder.GameObjectHolder"
  ]
}

### cgf_client_common.prefab_loader.PrefabLoader._PrefabLoader__startPrefabLoad

- Kind: method
- Signature: (self, prefab, go, vector, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_client_common.prefab_loader.PrefabLoader", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "prefab", 
      "go", 
      "vector", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client_common/cgf_client_common/prefab_loader.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_client_common.prefab_loader.PrefabLoader._cancelPrefabLoadRequests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_client_common.prefab_loader.PrefabLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/cgf_client_common/prefab_loader.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_client_common.prefab_loader.PrefabLoader._clearLoadingQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_client_common.prefab_loader.PrefabLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/cgf_client_common/prefab_loader.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_client_common.prefab_loader.PrefabLoader._destroy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_client_common.prefab_loader.PrefabLoader", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/cgf_client_common/prefab_loader.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_client_common.prefab_loader.PrefabLoader._flushLoadingQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_client_common.prefab_loader.PrefabLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/cgf_client_common/prefab_loader.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_client_common.prefab_loader.PrefabLoader.isReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_client_common.prefab_loader.PrefabLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/cgf_client_common/prefab_loader.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### cgf_client_common.prefab_loader.PrefabLoader.loadPrefab

- Kind: method
- Signature: (self, prefab, go, vector, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_client_common.prefab_loader.PrefabLoader", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "prefab", 
      "go", 
      "vector", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/cgf_client_common/prefab_loader.py", 
    "first_line": 28, 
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

- cgf_client_common.prefab_loader.GameObjectHolder — DECLARES_METHOD → cgf_client_common.prefab_loader.GameObjectHolder._destroy (Runtime class dictionary)
- cgf_client_common.prefab_loader.GameObjectHolder — DECLARES_METHOD → cgf_client_common.prefab_loader.GameObjectHolder._reset (Runtime class dictionary)
- cgf_client_common.prefab_loader.GameObjectHolder — DECLARES_PROPERTY → cgf_client_common.prefab_loader.GameObjectHolder.gameObject (Runtime property descriptor)
- cgf_client_common.prefab_loader.GameObjectHolder — DECLARES_PROPERTY → cgf_client_common.prefab_loader.GameObjectHolder.spaceID (Runtime property descriptor)
- cgf_client_common.prefab_loader.GameObjectHolder — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_client_common.prefab_loader.PrefabLoader — DECLARES_METHOD → cgf_client_common.prefab_loader.PrefabLoader._PrefabLoader__startPrefabLoad (Runtime class dictionary)
- cgf_client_common.prefab_loader.PrefabLoader — DECLARES_METHOD → cgf_client_common.prefab_loader.PrefabLoader._cancelPrefabLoadRequests (Runtime class dictionary)
- cgf_client_common.prefab_loader.PrefabLoader — DECLARES_METHOD → cgf_client_common.prefab_loader.PrefabLoader._clearLoadingQueue (Runtime class dictionary)
- cgf_client_common.prefab_loader.PrefabLoader — DECLARES_METHOD → cgf_client_common.prefab_loader.PrefabLoader._destroy (Runtime class dictionary)
- cgf_client_common.prefab_loader.PrefabLoader — DECLARES_METHOD → cgf_client_common.prefab_loader.PrefabLoader._flushLoadingQueue (Runtime class dictionary)
- cgf_client_common.prefab_loader.PrefabLoader — DECLARES_METHOD → cgf_client_common.prefab_loader.PrefabLoader.isReady (Runtime class dictionary)
- cgf_client_common.prefab_loader.PrefabLoader — DECLARES_METHOD → cgf_client_common.prefab_loader.PrefabLoader.loadPrefab (Runtime class dictionary)
- cgf_client_common.prefab_loader.PrefabLoader — INHERITS → cgf_client_common.game_object_holder.GameObjectHolder (Runtime class __bases__)
- cgf_client_common.prefab_loader — IMPORTS → CGF (Runtime module namespace reference)
- cgf_client_common.prefab_loader — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:51:20Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 15 relationships.
