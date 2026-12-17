# gui.game_control.wotlda.cache runtime API

- Module: gui.game_control.wotlda.cache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:06Z
- Symbols: 30
- Resources: 0

## Runtime symbols

### gui.game_control.wotlda.cache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "Any", 
    "CrewCache", 
    "Dict", 
    "EasyTankEquipCache", 
    "EquipmentForSubscribersCache", 
    "FileLocalCache", 
    "LAST_UPDATE_TIMESTAMP", 
    "SupportedWTRRange", 
    "WotldaCache", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "os"
  ]
}

### gui.game_control.wotlda.cache.CrewCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_CACHE_TYPE", 
    "getLoadout"
  ], 
  "bases": [
    "gui.game_control.wotlda.cache.WotldaCache"
  ]
}

### gui.game_control.wotlda.cache.CrewCache.getLoadout

- Kind: method
- Signature: (self, vehicleID, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.cache.CrewCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/cache.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.wotlda.cache.Dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### gui.game_control.wotlda.cache.EasyTankEquipCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_CACHE_TYPE", 
    "getLoadout"
  ], 
  "bases": [
    "gui.game_control.wotlda.cache.WotldaCache"
  ]
}

### gui.game_control.wotlda.cache.EasyTankEquipCache.getLoadout

- Kind: method
- Signature: (self, vehicleID, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.cache.EasyTankEquipCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/cache.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.wotlda.cache.EquipmentForSubscribersCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_CACHE_TYPE", 
    "getLoadout"
  ], 
  "bases": [
    "gui.game_control.wotlda.cache.WotldaCache"
  ]
}

### gui.game_control.wotlda.cache.EquipmentForSubscribersCache.getLoadout

- Kind: method
- Signature: (self, vehicleID, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.cache.EquipmentForSubscribersCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/cache.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.wotlda.cache.FileLocalCache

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

### gui.game_control.wotlda.cache.FileLocalCache._buildLocalCachePath

- Kind: method
- Signature: (self, space, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.cache.FileLocalCache", 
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

### gui.game_control.wotlda.cache.FileLocalCache._getCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.cache.FileLocalCache", 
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

### gui.game_control.wotlda.cache.FileLocalCache._onRead

- Kind: method
- Signature: (self, src)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.cache.FileLocalCache", 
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

### gui.game_control.wotlda.cache.FileLocalCache._setCache

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.cache.FileLocalCache", 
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

### gui.game_control.wotlda.cache.FileLocalCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.cache.FileLocalCache", 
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

### gui.game_control.wotlda.cache.FileLocalCache.read

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.cache.FileLocalCache", 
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

### gui.game_control.wotlda.cache.FileLocalCache.write

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.cache.FileLocalCache", 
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

### gui.game_control.wotlda.cache.LAST_UPDATE_TIMESTAMP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.wotlda.cache.SupportedWTRRange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "GOLD", 
    "LEGEND", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "allRanges"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.wotlda.cache.SupportedWTRRange.allRanges

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.cache.SupportedWTRRange", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/constants.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wotlda.cache.WotldaCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_CACHE_TYPE", 
    "_getCache", 
    "_setCache", 
    "clear", 
    "clearCache", 
    "deleteCacheFile", 
    "getLoadout", 
    "getUpdatedAtTimestamp", 
    "isCacheEmpty", 
    "update"
  ], 
  "bases": [
    "helpers.local_cache.FileLocalCache"
  ]
}

### gui.game_control.wotlda.cache.WotldaCache._getCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.cache.WotldaCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/cache.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wotlda.cache.WotldaCache._setCache

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.cache.WotldaCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/cache.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wotlda.cache.WotldaCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.cache.WotldaCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/cache.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wotlda.cache.WotldaCache.clearCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.cache.WotldaCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/cache.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wotlda.cache.WotldaCache.deleteCacheFile

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.cache.WotldaCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/cache.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wotlda.cache.WotldaCache.getLoadout

- Kind: method
- Signature: (self, vehicleID, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.cache.WotldaCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/cache.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.wotlda.cache.WotldaCache.getUpdatedAtTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.cache.WotldaCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/cache.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wotlda.cache.WotldaCache.isCacheEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.cache.WotldaCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/cache.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wotlda.cache.WotldaCache.update

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wotlda.cache.WotldaCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wotlda/cache.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wotlda.cache._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.game_control.wotlda.cache.CrewCache — DECLARES_METHOD → gui.game_control.wotlda.cache.CrewCache.getLoadout (Runtime class dictionary)
- gui.game_control.wotlda.cache.CrewCache — INHERITS → gui.game_control.wotlda.cache.WotldaCache (Runtime class __bases__)
- gui.game_control.wotlda.cache.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.game_control.wotlda.cache.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- gui.game_control.wotlda.cache.EasyTankEquipCache — DECLARES_METHOD → gui.game_control.wotlda.cache.EasyTankEquipCache.getLoadout (Runtime class dictionary)
- gui.game_control.wotlda.cache.EasyTankEquipCache — INHERITS → gui.game_control.wotlda.cache.WotldaCache (Runtime class __bases__)
- gui.game_control.wotlda.cache.EquipmentForSubscribersCache — DECLARES_METHOD → gui.game_control.wotlda.cache.EquipmentForSubscribersCache.getLoadout (Runtime class dictionary)
- gui.game_control.wotlda.cache.EquipmentForSubscribersCache — INHERITS → gui.game_control.wotlda.cache.WotldaCache (Runtime class __bases__)
- gui.game_control.wotlda.cache.FileLocalCache — DECLARES_METHOD → gui.game_control.wotlda.cache.FileLocalCache._buildLocalCachePath (Runtime class dictionary)
- gui.game_control.wotlda.cache.FileLocalCache — DECLARES_METHOD → gui.game_control.wotlda.cache.FileLocalCache._getCache (Runtime class dictionary)
- gui.game_control.wotlda.cache.FileLocalCache — DECLARES_METHOD → gui.game_control.wotlda.cache.FileLocalCache._onRead (Runtime class dictionary)
- gui.game_control.wotlda.cache.FileLocalCache — DECLARES_METHOD → gui.game_control.wotlda.cache.FileLocalCache._setCache (Runtime class dictionary)
- gui.game_control.wotlda.cache.FileLocalCache — DECLARES_METHOD → gui.game_control.wotlda.cache.FileLocalCache.clear (Runtime class dictionary)
- gui.game_control.wotlda.cache.FileLocalCache — DECLARES_METHOD → gui.game_control.wotlda.cache.FileLocalCache.read (Runtime class dictionary)
- gui.game_control.wotlda.cache.FileLocalCache — DECLARES_METHOD → gui.game_control.wotlda.cache.FileLocalCache.write (Runtime class dictionary)
- gui.game_control.wotlda.cache.FileLocalCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wotlda.cache.SupportedWTRRange — DECLARES_METHOD → gui.game_control.wotlda.cache.SupportedWTRRange.allRanges (Runtime class dictionary)
- gui.game_control.wotlda.cache.SupportedWTRRange — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.wotlda.cache.WotldaCache — DECLARES_METHOD → gui.game_control.wotlda.cache.WotldaCache._getCache (Runtime class dictionary)
- gui.game_control.wotlda.cache.WotldaCache — DECLARES_METHOD → gui.game_control.wotlda.cache.WotldaCache._setCache (Runtime class dictionary)
- gui.game_control.wotlda.cache.WotldaCache — DECLARES_METHOD → gui.game_control.wotlda.cache.WotldaCache.clear (Runtime class dictionary)
- gui.game_control.wotlda.cache.WotldaCache — DECLARES_METHOD → gui.game_control.wotlda.cache.WotldaCache.clearCache (Runtime class dictionary)
- gui.game_control.wotlda.cache.WotldaCache — DECLARES_METHOD → gui.game_control.wotlda.cache.WotldaCache.deleteCacheFile (Runtime class dictionary)
- gui.game_control.wotlda.cache.WotldaCache — DECLARES_METHOD → gui.game_control.wotlda.cache.WotldaCache.getLoadout (Runtime class dictionary)
- gui.game_control.wotlda.cache.WotldaCache — DECLARES_METHOD → gui.game_control.wotlda.cache.WotldaCache.getUpdatedAtTimestamp (Runtime class dictionary)
- gui.game_control.wotlda.cache.WotldaCache — DECLARES_METHOD → gui.game_control.wotlda.cache.WotldaCache.isCacheEmpty (Runtime class dictionary)
- gui.game_control.wotlda.cache.WotldaCache — DECLARES_METHOD → gui.game_control.wotlda.cache.WotldaCache.update (Runtime class dictionary)
- gui.game_control.wotlda.cache.WotldaCache — INHERITS → helpers.local_cache.FileLocalCache (Runtime class __bases__)
- gui.game_control.wotlda.cache — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.wotlda.cache — IMPORTS → logging (Runtime module namespace reference)
- gui.game_control.wotlda.cache — IMPORTS → os (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:06Z | runtime_introspection | Read-only REPL inventory: 30 symbols and 31 relationships.
