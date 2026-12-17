# tutorial.cache runtime API

- Module: tutorial.cache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:42Z
- Symbols: 30
- Resources: 0

## Runtime symbols

### tutorial.cache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "attribute_count": 11, 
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
  "owner_class": "tutorial.cache.FileLocalCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "space", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/local_cache.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.cache.FileLocalCache._getCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.cache.FileLocalCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/local_cache.py", 
    "first_line": 339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.cache.FileLocalCache._onRead

- Kind: method
- Signature: (self, src)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.cache.FileLocalCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "src"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/local_cache.py", 
    "first_line": 331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.cache.FileLocalCache._setCache

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.cache.FileLocalCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/local_cache.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.cache.FileLocalCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.cache.FileLocalCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/local_cache.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.cache.FileLocalCache.read

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.cache.FileLocalCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/local_cache.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.cache.FileLocalCache.write

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.cache.FileLocalCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/local_cache.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 18, 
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
  "owner_class": "tutorial.cache.TutorialCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/cache.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.cache.TutorialCache._getCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.cache.TutorialCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/cache.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.cache.TutorialCache._setCache

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.cache.TutorialCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/cache.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.cache.TutorialCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.cache.TutorialCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/cache.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.cache.TutorialCache.clearChapterData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.cache.TutorialCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/cache.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.cache.TutorialCache.currentChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.cache.TutorialCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/cache.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.cache.TutorialCache.flags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.cache.TutorialCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/cache.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.cache.TutorialCache.getLocalCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.cache.TutorialCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/cache.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.cache.TutorialCache.getSpace

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.cache.TutorialCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/cache.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.cache.TutorialCache.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.cache.TutorialCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/cache.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.cache.TutorialCache.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.cache.TutorialCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/cache.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.cache.TutorialCache.isRefused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.cache.TutorialCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/cache.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.cache.TutorialCache.setFinished

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.cache.TutorialCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/cache.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.cache.TutorialCache.setLocalCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.cache.TutorialCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "flush"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/tutorial/cache.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.cache.TutorialCache.setRefused

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.cache.TutorialCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "flag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/cache.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.cache.TutorialCache.setSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.cache.TutorialCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "space", 
      "init", 
      "ioEnabled"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/tutorial/cache.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.cache.TutorialCache.update

- Kind: method
- Signature: (self, currentChapter, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.cache.TutorialCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currentChapter", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/cache.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.cache.TutorialCache.wasReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.cache.TutorialCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/tutorial/cache.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### tutorial.cache.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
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

- 2026-12-17T13:13:42Z | runtime_introspection | Read-only REPL inventory: 30 symbols and 28 relationships.
