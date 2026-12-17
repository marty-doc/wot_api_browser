# skeletons.dynamic_objects_cache runtime API

- Module: skeletons.dynamic_objects_cache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:21Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### skeletons.dynamic_objects_cache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "IBattleDynamicObjectsCache"
  ]
}

### skeletons.dynamic_objects_cache.IBattleDynamicObjectsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getConfig", 
    "getFeaturesConfig", 
    "load", 
    "unload"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### skeletons.dynamic_objects_cache.IBattleDynamicObjectsCache.getConfig

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.dynamic_objects_cache.IBattleDynamicObjectsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/dynamic_objects_cache.py", 
    "first_line": 3, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.dynamic_objects_cache.IBattleDynamicObjectsCache.getFeaturesConfig

- Kind: method
- Signature: (self, feature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.dynamic_objects_cache.IBattleDynamicObjectsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "feature"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/dynamic_objects_cache.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.dynamic_objects_cache.IBattleDynamicObjectsCache.load

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.dynamic_objects_cache.IBattleDynamicObjectsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/dynamic_objects_cache.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.dynamic_objects_cache.IBattleDynamicObjectsCache.unload

- Kind: method
- Signature: (self, arenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.dynamic_objects_cache.IBattleDynamicObjectsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/dynamic_objects_cache.py", 
    "first_line": 12, 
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

- skeletons.dynamic_objects_cache.IBattleDynamicObjectsCache — DECLARES_METHOD → skeletons.dynamic_objects_cache.IBattleDynamicObjectsCache.getConfig (Runtime class dictionary)
- skeletons.dynamic_objects_cache.IBattleDynamicObjectsCache — DECLARES_METHOD → skeletons.dynamic_objects_cache.IBattleDynamicObjectsCache.getFeaturesConfig (Runtime class dictionary)
- skeletons.dynamic_objects_cache.IBattleDynamicObjectsCache — DECLARES_METHOD → skeletons.dynamic_objects_cache.IBattleDynamicObjectsCache.load (Runtime class dictionary)
- skeletons.dynamic_objects_cache.IBattleDynamicObjectsCache — DECLARES_METHOD → skeletons.dynamic_objects_cache.IBattleDynamicObjectsCache.unload (Runtime class dictionary)
- skeletons.dynamic_objects_cache.IBattleDynamicObjectsCache — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:21Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 5 relationships.
