# skeletons.vehicle_appearance_cache runtime API

- Module: skeletons.vehicle_appearance_cache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:07Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### skeletons.vehicle_appearance_cache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "IAppearanceCache"
  ]
}

### skeletons.vehicle_appearance_cache.IAppearanceCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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
  "owner_class": "skeletons.vehicle_appearance_cache.IAppearanceCache"
}

### skeletons.vehicle_appearance_cache.IAppearanceCache.getAppearance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.vehicle_appearance_cache.IAppearanceCache"
}

### skeletons.vehicle_appearance_cache.IAppearanceCache.loadResources

- Kind: method
- Signature: (self, compactDescr, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.vehicle_appearance_cache.IAppearanceCache"
}

### skeletons.vehicle_appearance_cache.IAppearanceCache.removeAppearance

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.vehicle_appearance_cache.IAppearanceCache"
}

### skeletons.vehicle_appearance_cache.IAppearanceCache.stopLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.vehicle_appearance_cache.IAppearanceCache"
}

### skeletons.vehicle_appearance_cache.IAppearanceCache.unloadResources

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.vehicle_appearance_cache.IAppearanceCache"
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

- 2026-12-13T12:36:07Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 7 relationships.
