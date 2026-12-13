# gui.battle_control.battle_cache runtime API

- Module: gui.battle_control.battle_cache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:42:59Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### gui.battle_control.battle_cache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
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
  "attribute_count": 10, 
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
  "owner_class": "gui.battle_control.battle_cache.BattleClientCache"
}

### gui.battle_control.battle_cache.BattleClientCache._unpackRecord

- Kind: method
- Signature: (cls, record, chunk)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.BattleClientCache"
}

### gui.battle_control.battle_cache.BattleClientCache._unpackRecordHeader

- Kind: method
- Signature: (cls, offset, buf)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.BattleClientCache"
}

### gui.battle_control.battle_cache.BattleClientCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.BattleClientCache"
}

### gui.battle_control.battle_cache.BattleClientCache.getRecord

- Kind: method
- Signature: (self, recordClass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.BattleClientCache"
}

### gui.battle_control.battle_cache.BattleClientCache.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.BattleClientCache"
}

### gui.battle_control.battle_cache.BattleClientCache.save

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.BattleClientCache"
}

### gui.battle_control.battle_cache.IBattleClientCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "owner_class": "gui.battle_control.battle_cache.IBattleClientCache"
}

### gui.battle_control.battle_cache.IBattleClientCache.getRecord

- Kind: method
- Signature: (self, recordClass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.IBattleClientCache"
}

### gui.battle_control.battle_cache.IBattleClientCache.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.IBattleClientCache"
}

### gui.battle_control.battle_cache.IBattleClientCache.save

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.battle_cache.IBattleClientCache"
}

### gui.battle_control.battle_cache.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.battle_cache.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.battle_cache.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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
  "callable": true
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

- 2026-12-12T22:42:59Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 16 relationships.
