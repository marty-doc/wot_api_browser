# helpers.caches.w2gt_cache runtime API

- Module: helpers.caches.w2gt_cache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:15Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### helpers.caches.w2gt_cache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "FileLocalCache", 
    "W2gtCache", 
    "absolute_import"
  ]
}

### helpers.caches.w2gt_cache.FileLocalCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_FileLocalCache__internal", 
    "_buildLocalCachePath", 
    "_getCache", 
    "_io", 
    "_ioEnabled", 
    "_onRead", 
    "_setCache", 
    "clear", 
    "onRead", 
    "read", 
    "write"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.caches.w2gt_cache.FileLocalCache._buildLocalCachePath

- Kind: method
- Signature: (self, space, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.caches.w2gt_cache.FileLocalCache"
}

### helpers.caches.w2gt_cache.FileLocalCache._getCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.caches.w2gt_cache.FileLocalCache"
}

### helpers.caches.w2gt_cache.FileLocalCache._onRead

- Kind: method
- Signature: (self, src)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.caches.w2gt_cache.FileLocalCache"
}

### helpers.caches.w2gt_cache.FileLocalCache._setCache

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.caches.w2gt_cache.FileLocalCache"
}

### helpers.caches.w2gt_cache.FileLocalCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.caches.w2gt_cache.FileLocalCache"
}

### helpers.caches.w2gt_cache.FileLocalCache.read

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.caches.w2gt_cache.FileLocalCache"
}

### helpers.caches.w2gt_cache.FileLocalCache.write

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.caches.w2gt_cache.FileLocalCache"
}

### helpers.caches.w2gt_cache.W2gtCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_PROGRESS", 
    "_VERSION", 
    "_getCache", 
    "_setCache", 
    "clear", 
    "get", 
    "getData", 
    "getProgress", 
    "isRequestSaved", 
    "saveProgress", 
    "saveRequest"
  ], 
  "bases": [
    "helpers.local_cache.FileLocalCache"
  ]
}

### helpers.caches.w2gt_cache.W2gtCache._getCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.caches.w2gt_cache.W2gtCache"
}

### helpers.caches.w2gt_cache.W2gtCache._setCache

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.caches.w2gt_cache.W2gtCache"
}

### helpers.caches.w2gt_cache.W2gtCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.caches.w2gt_cache.W2gtCache"
}

### helpers.caches.w2gt_cache.W2gtCache.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.caches.w2gt_cache.W2gtCache"
}

### helpers.caches.w2gt_cache.W2gtCache.getData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.caches.w2gt_cache.W2gtCache"
}

### helpers.caches.w2gt_cache.W2gtCache.getProgress

- Kind: method
- Signature: (self, arenaUniqueID, playerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.caches.w2gt_cache.W2gtCache"
}

### helpers.caches.w2gt_cache.W2gtCache.isRequestSaved

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.caches.w2gt_cache.W2gtCache"
}

### helpers.caches.w2gt_cache.W2gtCache.saveProgress

- Kind: method
- Signature: (self, arenaUniqueID, playerID, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.caches.w2gt_cache.W2gtCache"
}

### helpers.caches.w2gt_cache.W2gtCache.saveRequest

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.caches.w2gt_cache.W2gtCache"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- helpers.caches.w2gt_cache.FileLocalCache — DECLARES_METHOD → helpers.caches.w2gt_cache.FileLocalCache._buildLocalCachePath (Runtime class dictionary)
- helpers.caches.w2gt_cache.FileLocalCache — DECLARES_METHOD → helpers.caches.w2gt_cache.FileLocalCache._getCache (Runtime class dictionary)
- helpers.caches.w2gt_cache.FileLocalCache — DECLARES_METHOD → helpers.caches.w2gt_cache.FileLocalCache._onRead (Runtime class dictionary)
- helpers.caches.w2gt_cache.FileLocalCache — DECLARES_METHOD → helpers.caches.w2gt_cache.FileLocalCache._setCache (Runtime class dictionary)
- helpers.caches.w2gt_cache.FileLocalCache — DECLARES_METHOD → helpers.caches.w2gt_cache.FileLocalCache.clear (Runtime class dictionary)
- helpers.caches.w2gt_cache.FileLocalCache — DECLARES_METHOD → helpers.caches.w2gt_cache.FileLocalCache.read (Runtime class dictionary)
- helpers.caches.w2gt_cache.FileLocalCache — DECLARES_METHOD → helpers.caches.w2gt_cache.FileLocalCache.write (Runtime class dictionary)
- helpers.caches.w2gt_cache.FileLocalCache — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.caches.w2gt_cache.W2gtCache — DECLARES_METHOD → helpers.caches.w2gt_cache.W2gtCache._getCache (Runtime class dictionary)
- helpers.caches.w2gt_cache.W2gtCache — DECLARES_METHOD → helpers.caches.w2gt_cache.W2gtCache._setCache (Runtime class dictionary)
- helpers.caches.w2gt_cache.W2gtCache — DECLARES_METHOD → helpers.caches.w2gt_cache.W2gtCache.clear (Runtime class dictionary)
- helpers.caches.w2gt_cache.W2gtCache — DECLARES_METHOD → helpers.caches.w2gt_cache.W2gtCache.get (Runtime class dictionary)
- helpers.caches.w2gt_cache.W2gtCache — DECLARES_METHOD → helpers.caches.w2gt_cache.W2gtCache.getData (Runtime class dictionary)
- helpers.caches.w2gt_cache.W2gtCache — DECLARES_METHOD → helpers.caches.w2gt_cache.W2gtCache.getProgress (Runtime class dictionary)
- helpers.caches.w2gt_cache.W2gtCache — DECLARES_METHOD → helpers.caches.w2gt_cache.W2gtCache.isRequestSaved (Runtime class dictionary)
- helpers.caches.w2gt_cache.W2gtCache — DECLARES_METHOD → helpers.caches.w2gt_cache.W2gtCache.saveProgress (Runtime class dictionary)
- helpers.caches.w2gt_cache.W2gtCache — DECLARES_METHOD → helpers.caches.w2gt_cache.W2gtCache.saveRequest (Runtime class dictionary)
- helpers.caches.w2gt_cache.W2gtCache — INHERITS → helpers.local_cache.FileLocalCache (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:31:15Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 18 relationships.
