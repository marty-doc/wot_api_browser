# skeletons.vehicle_appearance_cache runtime API

- Module: skeletons.vehicle_appearance_cache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:35Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### skeletons.vehicle_appearance_cache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "IAppearanceCache"
  ]
}

### skeletons.vehicle_appearance_cache.IAppearanceCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "clear", 
    "getAppearance", 
    "loadResources", 
    "removeAppearance", 
    "stopLoading", 
    "unloadResources"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### skeletons.vehicle_appearance_cache.IAppearanceCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.vehicle_appearance_cache.IAppearanceCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/vehicle_appearance_cache.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.vehicle_appearance_cache.IAppearanceCache.getAppearance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.vehicle_appearance_cache.IAppearanceCache", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "vId", 
      "vInfo", 
      "callback", 
      "strCD", 
      "needLoad"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      "True"
    ], 
    "filename": "scripts/client/skeletons/vehicle_appearance_cache.py", 
    "first_line": 2, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.vehicle_appearance_cache.IAppearanceCache.loadResources

- Kind: method
- Signature: (self, compactDescr, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.vehicle_appearance_cache.IAppearanceCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "compactDescr", 
      "prereqs"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/vehicle_appearance_cache.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.vehicle_appearance_cache.IAppearanceCache.removeAppearance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.vehicle_appearance_cache.IAppearanceCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vId", 
      "strCD"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/vehicle_appearance_cache.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.vehicle_appearance_cache.IAppearanceCache.stopLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.vehicle_appearance_cache.IAppearanceCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vId", 
      "strCD"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/vehicle_appearance_cache.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.vehicle_appearance_cache.IAppearanceCache.unloadResources

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.vehicle_appearance_cache.IAppearanceCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/vehicle_appearance_cache.py", 
    "first_line": 46, 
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

- skeletons.vehicle_appearance_cache.IAppearanceCache — DECLARES_METHOD → skeletons.vehicle_appearance_cache.IAppearanceCache.clear (Runtime class dictionary)
- skeletons.vehicle_appearance_cache.IAppearanceCache — DECLARES_METHOD → skeletons.vehicle_appearance_cache.IAppearanceCache.getAppearance (Runtime class dictionary)
- skeletons.vehicle_appearance_cache.IAppearanceCache — DECLARES_METHOD → skeletons.vehicle_appearance_cache.IAppearanceCache.loadResources (Runtime class dictionary)
- skeletons.vehicle_appearance_cache.IAppearanceCache — DECLARES_METHOD → skeletons.vehicle_appearance_cache.IAppearanceCache.removeAppearance (Runtime class dictionary)
- skeletons.vehicle_appearance_cache.IAppearanceCache — DECLARES_METHOD → skeletons.vehicle_appearance_cache.IAppearanceCache.stopLoading (Runtime class dictionary)
- skeletons.vehicle_appearance_cache.IAppearanceCache — DECLARES_METHOD → skeletons.vehicle_appearance_cache.IAppearanceCache.unloadResources (Runtime class dictionary)
- skeletons.vehicle_appearance_cache.IAppearanceCache — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:35Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 7 relationships.
