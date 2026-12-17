# gui.battle_control.battle_cache runtime API

- Module: gui.battle_control.battle_cache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:54Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### gui.battle_control.battle_cache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BattleClientCache", 
    "BigWorld", 
    "IBattleClientCache", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "_CACHE_MAX_LENGTH", 
    "_RECORD_HEADER_FORMAT", 
    "_RECORD_HEADER_SIZE", 
    "absolute_import", 
    "cache_records", 
    "struct", 
    "viewvalues"
  ]
}

### gui.battle_control.battle_cache.BattleClientCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_packRecord", 
    "_unpackRecord", 
    "_unpackRecordHeader", 
    "clear", 
    "getRecord", 
    "load", 
    "save"
  ], 
  "bases": [
    "skeletons.gui.battle_session.IBattleClientCache"
  ]
}

### gui.battle_control.battle_cache.BattleClientCache._packRecord

- Kind: method
- Signature: (cls, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.BattleClientCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "record"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/__init__.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.BattleClientCache._unpackRecord

- Kind: method
- Signature: (cls, record, chunk)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.BattleClientCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "record", 
      "chunk"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/__init__.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.BattleClientCache._unpackRecordHeader

- Kind: method
- Signature: (cls, offset, buf)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.BattleClientCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "offset", 
      "buf"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/__init__.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.BattleClientCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.BattleClientCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/__init__.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.BattleClientCache.getRecord

- Kind: method
- Signature: (self, recordClass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.BattleClientCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "recordClass"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/__init__.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.BattleClientCache.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.BattleClientCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/__init__.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.BattleClientCache.save

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.BattleClientCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/battle_cache/__init__.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.IBattleClientCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "clear", 
    "getRecord", 
    "load", 
    "save"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.battle_cache.IBattleClientCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.IBattleClientCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.IBattleClientCache.getRecord

- Kind: method
- Signature: (self, recordClass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.IBattleClientCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "recordClass"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 484, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.IBattleClientCache.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.IBattleClientCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.IBattleClientCache.save

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.IBattleClientCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 490, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.battle_cache.LOG_DEBUG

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

### gui.battle_control.battle_cache.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.battle_cache.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.battle_control.battle_cache._CACHE_MAX_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_control.battle_cache._RECORD_HEADER_FORMAT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_control.battle_cache._RECORD_HEADER_SIZE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_control.battle_cache.viewvalues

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
    "first_line": 296, 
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

- gui.battle_control.battle_cache.BattleClientCache — DECLARES_METHOD → gui.battle_control.battle_cache.BattleClientCache._packRecord (Runtime class dictionary)
- gui.battle_control.battle_cache.BattleClientCache — DECLARES_METHOD → gui.battle_control.battle_cache.BattleClientCache._unpackRecord (Runtime class dictionary)
- gui.battle_control.battle_cache.BattleClientCache — DECLARES_METHOD → gui.battle_control.battle_cache.BattleClientCache._unpackRecordHeader (Runtime class dictionary)
- gui.battle_control.battle_cache.BattleClientCache — DECLARES_METHOD → gui.battle_control.battle_cache.BattleClientCache.clear (Runtime class dictionary)
- gui.battle_control.battle_cache.BattleClientCache — DECLARES_METHOD → gui.battle_control.battle_cache.BattleClientCache.getRecord (Runtime class dictionary)
- gui.battle_control.battle_cache.BattleClientCache — DECLARES_METHOD → gui.battle_control.battle_cache.BattleClientCache.load (Runtime class dictionary)
- gui.battle_control.battle_cache.BattleClientCache — DECLARES_METHOD → gui.battle_control.battle_cache.BattleClientCache.save (Runtime class dictionary)
- gui.battle_control.battle_cache.BattleClientCache — INHERITS → skeletons.gui.battle_session.IBattleClientCache (Runtime class __bases__)
- gui.battle_control.battle_cache.IBattleClientCache — DECLARES_METHOD → gui.battle_control.battle_cache.IBattleClientCache.clear (Runtime class dictionary)
- gui.battle_control.battle_cache.IBattleClientCache — DECLARES_METHOD → gui.battle_control.battle_cache.IBattleClientCache.getRecord (Runtime class dictionary)
- gui.battle_control.battle_cache.IBattleClientCache — DECLARES_METHOD → gui.battle_control.battle_cache.IBattleClientCache.load (Runtime class dictionary)
- gui.battle_control.battle_cache.IBattleClientCache — DECLARES_METHOD → gui.battle_control.battle_cache.IBattleClientCache.save (Runtime class dictionary)
- gui.battle_control.battle_cache.IBattleClientCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.battle_cache — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.battle_control.battle_cache — IMPORTS → gui.battle_control.battle_cache.cache_records (Runtime module namespace reference)
- gui.battle_control.battle_cache — IMPORTS → struct (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:54Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 16 relationships.
