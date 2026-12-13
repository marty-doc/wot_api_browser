# tutorial.cache runtime API

- Module: tutorial.cache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:58Z
- Symbols: 30
- Resources: 0

## Runtime symbols

### tutorial.cache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "FileLocalCache", 
    "TUTORIAL_VERSION", 
    "TutorialCache", 
    "absolute_import", 
    "constants", 
    "viewitems"
  ]
}

### tutorial.cache.FileLocalCache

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

### tutorial.cache.FileLocalCache._buildLocalCachePath

- Kind: method
- Signature: (self, space, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.cache.FileLocalCache"
}

### tutorial.cache.FileLocalCache._getCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.cache.FileLocalCache"
}

### tutorial.cache.FileLocalCache._onRead

- Kind: method
- Signature: (self, src)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.cache.FileLocalCache"
}

### tutorial.cache.FileLocalCache._setCache

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.cache.FileLocalCache"
}

### tutorial.cache.FileLocalCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.cache.FileLocalCache"
}

### tutorial.cache.FileLocalCache.read

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.cache.FileLocalCache"
}

### tutorial.cache.FileLocalCache.write

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.cache.FileLocalCache"
}

### tutorial.cache.TUTORIAL_VERSION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### tutorial.cache.TutorialCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_TutorialCache__current", 
    "_getCache", 
    "_setCache", 
    "clear", 
    "clearChapterData", 
    "currentChapter", 
    "flags", 
    "getLocalCtx", 
    "getSpace", 
    "isEmpty", 
    "isFinished", 
    "isRefused", 
    "setFinished", 
    "setLocalCtx", 
    "setRefused", 
    "setSpace", 
    "update", 
    "wasReset"
  ], 
  "bases": [
    "helpers.local_cache.FileLocalCache"
  ]
}

### tutorial.cache.TutorialCache._TutorialCache__current

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.cache.TutorialCache"
}

### tutorial.cache.TutorialCache._getCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.cache.TutorialCache"
}

### tutorial.cache.TutorialCache._setCache

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.cache.TutorialCache"
}

### tutorial.cache.TutorialCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.cache.TutorialCache"
}

### tutorial.cache.TutorialCache.clearChapterData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.cache.TutorialCache"
}

### tutorial.cache.TutorialCache.currentChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.cache.TutorialCache"
}

### tutorial.cache.TutorialCache.flags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.cache.TutorialCache"
}

### tutorial.cache.TutorialCache.getLocalCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.cache.TutorialCache"
}

### tutorial.cache.TutorialCache.getSpace

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.cache.TutorialCache"
}

### tutorial.cache.TutorialCache.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.cache.TutorialCache"
}

### tutorial.cache.TutorialCache.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.cache.TutorialCache"
}

### tutorial.cache.TutorialCache.isRefused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.cache.TutorialCache"
}

### tutorial.cache.TutorialCache.setFinished

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.cache.TutorialCache"
}

### tutorial.cache.TutorialCache.setLocalCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.cache.TutorialCache"
}

### tutorial.cache.TutorialCache.setRefused

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.cache.TutorialCache"
}

### tutorial.cache.TutorialCache.setSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.cache.TutorialCache"
}

### tutorial.cache.TutorialCache.update

- Kind: method
- Signature: (self, currentChapter, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.cache.TutorialCache"
}

### tutorial.cache.TutorialCache.wasReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.cache.TutorialCache"
}

### tutorial.cache.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- tutorial.cache.FileLocalCache — DECLARES_METHOD → tutorial.cache.FileLocalCache._buildLocalCachePath (Runtime class dictionary)
- tutorial.cache.FileLocalCache — DECLARES_METHOD → tutorial.cache.FileLocalCache._getCache (Runtime class dictionary)
- tutorial.cache.FileLocalCache — DECLARES_METHOD → tutorial.cache.FileLocalCache._onRead (Runtime class dictionary)
- tutorial.cache.FileLocalCache — DECLARES_METHOD → tutorial.cache.FileLocalCache._setCache (Runtime class dictionary)
- tutorial.cache.FileLocalCache — DECLARES_METHOD → tutorial.cache.FileLocalCache.clear (Runtime class dictionary)
- tutorial.cache.FileLocalCache — DECLARES_METHOD → tutorial.cache.FileLocalCache.read (Runtime class dictionary)
- tutorial.cache.FileLocalCache — DECLARES_METHOD → tutorial.cache.FileLocalCache.write (Runtime class dictionary)
- tutorial.cache.FileLocalCache — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.cache.TutorialCache — DECLARES_METHOD → tutorial.cache.TutorialCache._TutorialCache__current (Runtime class dictionary)
- tutorial.cache.TutorialCache — DECLARES_METHOD → tutorial.cache.TutorialCache._getCache (Runtime class dictionary)
- tutorial.cache.TutorialCache — DECLARES_METHOD → tutorial.cache.TutorialCache._setCache (Runtime class dictionary)
- tutorial.cache.TutorialCache — DECLARES_METHOD → tutorial.cache.TutorialCache.clear (Runtime class dictionary)
- tutorial.cache.TutorialCache — DECLARES_METHOD → tutorial.cache.TutorialCache.clearChapterData (Runtime class dictionary)
- tutorial.cache.TutorialCache — DECLARES_METHOD → tutorial.cache.TutorialCache.currentChapter (Runtime class dictionary)
- tutorial.cache.TutorialCache — DECLARES_METHOD → tutorial.cache.TutorialCache.flags (Runtime class dictionary)
- tutorial.cache.TutorialCache — DECLARES_METHOD → tutorial.cache.TutorialCache.getLocalCtx (Runtime class dictionary)
- tutorial.cache.TutorialCache — DECLARES_METHOD → tutorial.cache.TutorialCache.getSpace (Runtime class dictionary)
- tutorial.cache.TutorialCache — DECLARES_METHOD → tutorial.cache.TutorialCache.isEmpty (Runtime class dictionary)
- tutorial.cache.TutorialCache — DECLARES_METHOD → tutorial.cache.TutorialCache.isFinished (Runtime class dictionary)
- tutorial.cache.TutorialCache — DECLARES_METHOD → tutorial.cache.TutorialCache.isRefused (Runtime class dictionary)
- tutorial.cache.TutorialCache — DECLARES_METHOD → tutorial.cache.TutorialCache.setFinished (Runtime class dictionary)
- tutorial.cache.TutorialCache — DECLARES_METHOD → tutorial.cache.TutorialCache.setLocalCtx (Runtime class dictionary)
- tutorial.cache.TutorialCache — DECLARES_METHOD → tutorial.cache.TutorialCache.setRefused (Runtime class dictionary)
- tutorial.cache.TutorialCache — DECLARES_METHOD → tutorial.cache.TutorialCache.setSpace (Runtime class dictionary)
- tutorial.cache.TutorialCache — DECLARES_METHOD → tutorial.cache.TutorialCache.update (Runtime class dictionary)
- tutorial.cache.TutorialCache — DECLARES_METHOD → tutorial.cache.TutorialCache.wasReset (Runtime class dictionary)
- tutorial.cache.TutorialCache — INHERITS → helpers.local_cache.FileLocalCache (Runtime class __bases__)
- tutorial.cache — IMPORTS → constants (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:58Z | runtime_introspection | Read-only REPL inventory: 30 symbols and 28 relationships.
