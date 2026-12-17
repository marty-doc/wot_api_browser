# backports.functools_lru_cache runtime API

- Module: backports.functools_lru_cache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:48:23Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### backports.functools_lru_cache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "RLock", 
    "_CacheInfo", 
    "_HashedSeq", 
    "_make_key", 
    "absolute_import", 
    "functools", 
    "lru_cache", 
    "namedtuple", 
    "update_wrapper"
  ]
}

### backports.functools_lru_cache.RLock

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/common/Lib/threading.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### backports.functools_lru_cache._CacheInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_CacheInfo(hits, misses, maxsize, currsize)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "currsize", 
    "hits", 
    "maxsize", 
    "misses"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### backports.functools_lru_cache._CacheInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "backports.functools_lru_cache._CacheInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### backports.functools_lru_cache._CacheInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _CacheInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "backports.functools_lru_cache._CacheInfo", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### backports.functools_lru_cache._CacheInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _CacheInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "backports.functools_lru_cache._CacheInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### backports.functools_lru_cache._CacheInfo.currsize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "backports.functools_lru_cache._CacheInfo"
}

### backports.functools_lru_cache._CacheInfo.hits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "backports.functools_lru_cache._CacheInfo"
}

### backports.functools_lru_cache._CacheInfo.maxsize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "backports.functools_lru_cache._CacheInfo"
}

### backports.functools_lru_cache._CacheInfo.misses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "backports.functools_lru_cache._CacheInfo"
}

### backports.functools_lru_cache._HashedSeq

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "hashvalue"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### backports.functools_lru_cache._make_key

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "args", 
      "kwds", 
      "typed", 
      "kwd_mark", 
      "fasttypes", 
      "sorted", 
      "tuple", 
      "type", 
      "len"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.tuple>", 
      "<default:__builtin__.set>", 
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.type>", 
      "<default:__builtin__.type>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "scripts/common/site-packages/backports.functools-lru-cache-1.6.4/backports/functools_lru_cache.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### backports.functools_lru_cache.lru_cache

- Kind: function
- Signature: (maxsize=100, typed=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "maxsize", 
      "typed"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "100", 
      "False"
    ], 
    "filename": "scripts/common/site-packages/backports.functools-lru-cache-1.6.4/backports/functools_lru_cache.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### backports.functools_lru_cache.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### backports.functools_lru_cache.update_wrapper

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "wrapper", 
      "wrapped", 
      "assigned", 
      "updated"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.tuple>", 
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/site-packages/backports.functools-lru-cache-1.6.4/backports/functools_lru_cache.py", 
    "first_line": 10, 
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

- backports.functools_lru_cache._CacheInfo — DECLARES_METHOD → backports.functools_lru_cache._CacheInfo._asdict (Runtime class dictionary)
- backports.functools_lru_cache._CacheInfo — DECLARES_METHOD → backports.functools_lru_cache._CacheInfo._make (Runtime class dictionary)
- backports.functools_lru_cache._CacheInfo — DECLARES_METHOD → backports.functools_lru_cache._CacheInfo._replace (Runtime class dictionary)
- backports.functools_lru_cache._CacheInfo — DECLARES_PROPERTY → backports.functools_lru_cache._CacheInfo.currsize (Runtime property descriptor)
- backports.functools_lru_cache._CacheInfo — DECLARES_PROPERTY → backports.functools_lru_cache._CacheInfo.hits (Runtime property descriptor)
- backports.functools_lru_cache._CacheInfo — DECLARES_PROPERTY → backports.functools_lru_cache._CacheInfo.maxsize (Runtime property descriptor)
- backports.functools_lru_cache._CacheInfo — DECLARES_PROPERTY → backports.functools_lru_cache._CacheInfo.misses (Runtime property descriptor)
- backports.functools_lru_cache._CacheInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- backports.functools_lru_cache._HashedSeq — INHERITS → __builtin__.list (Runtime class __bases__)
- backports.functools_lru_cache — IMPORTS → functools (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:48:23Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 10 relationships.
