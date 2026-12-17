# comp7_core.comp7_dyn_objects_cache runtime API

- Module: comp7_core.comp7_dyn_objects_cache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:58:24Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### comp7_core.comp7_dyn_objects_cache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ArenaType", 
    "BigWorld", 
    "CGF", 
    "Comp7DynObjects", 
    "DynObjectsBase", 
    "PoiType", 
    "_CONFIG_PATH", 
    "_PointsOfInterestConfig", 
    "_SpawnPointsConfig", 
    "_logger", 
    "absolute_import", 
    "logging"
  ]
}

### comp7_core.comp7_dyn_objects_cache.Comp7DynObjects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_AOE_HEAL_KEY", 
    "_Comp7DynObjects__ALL_KEYS", 
    "_Comp7DynObjects__collectPrefabsToCache", 
    "_Comp7DynObjects__isPoiTypePresentOnArena", 
    "_Comp7DynObjects__readPrefab", 
    "_ILLUMINATION_FLARE_KEY", 
    "_SPAWNPOINT_VISUAL_PATH_KEY", 
    "clear", 
    "destroy", 
    "getAoeHealPrefab", 
    "getPointOfInterestConfig", 
    "getSpawnPointsConfig", 
    "init"
  ], 
  "bases": [
    "dyn_objects_cache.DynObjectsBase"
  ]
}

### comp7_core.comp7_dyn_objects_cache.Comp7DynObjects._Comp7DynObjects__collectPrefabsToCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.comp7_dyn_objects_cache.Comp7DynObjects", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/comp7_dyn_objects_cache.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.comp7_dyn_objects_cache.Comp7DynObjects._Comp7DynObjects__isPoiTypePresentOnArena

- Kind: method
- Signature: (poiType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.comp7_dyn_objects_cache.Comp7DynObjects", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "poiType"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/comp7_dyn_objects_cache.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.comp7_dyn_objects_cache.Comp7DynObjects._Comp7DynObjects__readPrefab

- Kind: method
- Signature: (dataSection, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.comp7_dyn_objects_cache.Comp7DynObjects", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "dataSection", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/comp7_dyn_objects_cache.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.comp7_dyn_objects_cache.Comp7DynObjects.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.comp7_dyn_objects_cache.Comp7DynObjects", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/comp7_dyn_objects_cache.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.comp7_dyn_objects_cache.Comp7DynObjects.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.comp7_dyn_objects_cache.Comp7DynObjects", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/comp7_dyn_objects_cache.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.comp7_dyn_objects_cache.Comp7DynObjects.getAoeHealPrefab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.comp7_dyn_objects_cache.Comp7DynObjects", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/comp7_dyn_objects_cache.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.comp7_dyn_objects_cache.Comp7DynObjects.getPointOfInterestConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.comp7_dyn_objects_cache.Comp7DynObjects", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/comp7_dyn_objects_cache.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.comp7_dyn_objects_cache.Comp7DynObjects.getSpawnPointsConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.comp7_dyn_objects_cache.Comp7DynObjects", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/comp7_dyn_objects_cache.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.comp7_dyn_objects_cache.Comp7DynObjects.init

- Kind: method
- Signature: (self, dataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.comp7_dyn_objects_cache.Comp7DynObjects", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_core/scripts/client/comp7_core/comp7_dyn_objects_cache.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.comp7_dyn_objects_cache.DynObjectsBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "clear", 
    "destroy", 
    "getAimingCircleRestrictionEffect", 
    "getHealPointEffect", 
    "getInspiringEffect", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_core.comp7_dyn_objects_cache.DynObjectsBase.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.comp7_dyn_objects_cache.DynObjectsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.comp7_dyn_objects_cache.DynObjectsBase.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.comp7_dyn_objects_cache.DynObjectsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.comp7_dyn_objects_cache.DynObjectsBase.getAimingCircleRestrictionEffect

- Kind: method
- Signature: (self, equipment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.comp7_dyn_objects_cache.DynObjectsBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "equipment"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.comp7_dyn_objects_cache.DynObjectsBase.getHealPointEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.comp7_dyn_objects_cache.DynObjectsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.comp7_dyn_objects_cache.DynObjectsBase.getInspiringEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.comp7_dyn_objects_cache.DynObjectsBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.comp7_dyn_objects_cache.DynObjectsBase.init

- Kind: method
- Signature: (self, dataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.comp7_dyn_objects_cache.DynObjectsBase", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataSection"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.comp7_dyn_objects_cache.PoiType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ARTILLERY", 
    "ILLUMINATION_FLARE", 
    "RECON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7_core.comp7_dyn_objects_cache._CONFIG_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7_core.comp7_dyn_objects_cache._PointsOfInterestConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "createFromXML", 
    "getPointOfInterestPrefab", 
    "getPrefabs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_core.comp7_dyn_objects_cache._PointsOfInterestConfig.createFromXML

- Kind: method
- Signature: (cls, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.comp7_dyn_objects_cache._PointsOfInterestConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 556, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.comp7_dyn_objects_cache._PointsOfInterestConfig.getPointOfInterestPrefab

- Kind: method
- Signature: (self, radius)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.comp7_dyn_objects_cache._PointsOfInterestConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "radius"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.comp7_dyn_objects_cache._PointsOfInterestConfig.getPrefabs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.comp7_dyn_objects_cache._PointsOfInterestConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_SpawnPointsConfig__readColors", 
    "_SpawnPointsConfig__readVisualsPath", 
    "createFromXML", 
    "getColor", 
    "getVisualPath", 
    "overTerrainHeight", 
    "size"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig._SpawnPointsConfig__readColors

- Kind: method
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 528, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig._SpawnPointsConfig__readVisualsPath

- Kind: method
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "section"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 524, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig.createFromXML

- Kind: method
- Signature: (cls, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig.getColor

- Kind: method
- Signature: (self, isMyOwn, isConfirmed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isMyOwn", 
      "isConfirmed"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 506, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig.getVisualPath

- Kind: method
- Signature: (self, positionNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "positionNumber"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/dyn_objects_cache.py", 
    "first_line": 511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig.overTerrainHeight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig"
}

### comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig.size

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig"
}

### comp7_core.comp7_dyn_objects_cache._logger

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
      "type": "logging.RootLogger"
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

- comp7_core.comp7_dyn_objects_cache.Comp7DynObjects — DECLARES_METHOD → comp7_core.comp7_dyn_objects_cache.Comp7DynObjects._Comp7DynObjects__collectPrefabsToCache (Runtime class dictionary)
- comp7_core.comp7_dyn_objects_cache.Comp7DynObjects — DECLARES_METHOD → comp7_core.comp7_dyn_objects_cache.Comp7DynObjects._Comp7DynObjects__isPoiTypePresentOnArena (Runtime class dictionary)
- comp7_core.comp7_dyn_objects_cache.Comp7DynObjects — DECLARES_METHOD → comp7_core.comp7_dyn_objects_cache.Comp7DynObjects._Comp7DynObjects__readPrefab (Runtime class dictionary)
- comp7_core.comp7_dyn_objects_cache.Comp7DynObjects — DECLARES_METHOD → comp7_core.comp7_dyn_objects_cache.Comp7DynObjects.clear (Runtime class dictionary)
- comp7_core.comp7_dyn_objects_cache.Comp7DynObjects — DECLARES_METHOD → comp7_core.comp7_dyn_objects_cache.Comp7DynObjects.destroy (Runtime class dictionary)
- comp7_core.comp7_dyn_objects_cache.Comp7DynObjects — DECLARES_METHOD → comp7_core.comp7_dyn_objects_cache.Comp7DynObjects.getAoeHealPrefab (Runtime class dictionary)
- comp7_core.comp7_dyn_objects_cache.Comp7DynObjects — DECLARES_METHOD → comp7_core.comp7_dyn_objects_cache.Comp7DynObjects.getPointOfInterestConfig (Runtime class dictionary)
- comp7_core.comp7_dyn_objects_cache.Comp7DynObjects — DECLARES_METHOD → comp7_core.comp7_dyn_objects_cache.Comp7DynObjects.getSpawnPointsConfig (Runtime class dictionary)
- comp7_core.comp7_dyn_objects_cache.Comp7DynObjects — DECLARES_METHOD → comp7_core.comp7_dyn_objects_cache.Comp7DynObjects.init (Runtime class dictionary)
- comp7_core.comp7_dyn_objects_cache.Comp7DynObjects — INHERITS → dyn_objects_cache.DynObjectsBase (Runtime class __bases__)
- comp7_core.comp7_dyn_objects_cache.DynObjectsBase — DECLARES_METHOD → comp7_core.comp7_dyn_objects_cache.DynObjectsBase.clear (Runtime class dictionary)
- comp7_core.comp7_dyn_objects_cache.DynObjectsBase — DECLARES_METHOD → comp7_core.comp7_dyn_objects_cache.DynObjectsBase.destroy (Runtime class dictionary)
- comp7_core.comp7_dyn_objects_cache.DynObjectsBase — DECLARES_METHOD → comp7_core.comp7_dyn_objects_cache.DynObjectsBase.getAimingCircleRestrictionEffect (Runtime class dictionary)
- comp7_core.comp7_dyn_objects_cache.DynObjectsBase — DECLARES_METHOD → comp7_core.comp7_dyn_objects_cache.DynObjectsBase.getHealPointEffect (Runtime class dictionary)
- comp7_core.comp7_dyn_objects_cache.DynObjectsBase — DECLARES_METHOD → comp7_core.comp7_dyn_objects_cache.DynObjectsBase.getInspiringEffect (Runtime class dictionary)
- comp7_core.comp7_dyn_objects_cache.DynObjectsBase — DECLARES_METHOD → comp7_core.comp7_dyn_objects_cache.DynObjectsBase.init (Runtime class dictionary)
- comp7_core.comp7_dyn_objects_cache.DynObjectsBase — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_core.comp7_dyn_objects_cache.PoiType — INHERITS → enum.IntEnum (Runtime class __bases__)
- comp7_core.comp7_dyn_objects_cache._PointsOfInterestConfig — DECLARES_METHOD → comp7_core.comp7_dyn_objects_cache._PointsOfInterestConfig.createFromXML (Runtime class dictionary)
- comp7_core.comp7_dyn_objects_cache._PointsOfInterestConfig — DECLARES_METHOD → comp7_core.comp7_dyn_objects_cache._PointsOfInterestConfig.getPointOfInterestPrefab (Runtime class dictionary)
- comp7_core.comp7_dyn_objects_cache._PointsOfInterestConfig — DECLARES_METHOD → comp7_core.comp7_dyn_objects_cache._PointsOfInterestConfig.getPrefabs (Runtime class dictionary)
- comp7_core.comp7_dyn_objects_cache._PointsOfInterestConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig — DECLARES_METHOD → comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig._SpawnPointsConfig__readColors (Runtime class dictionary)
- comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig — DECLARES_METHOD → comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig._SpawnPointsConfig__readVisualsPath (Runtime class dictionary)
- comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig — DECLARES_METHOD → comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig.createFromXML (Runtime class dictionary)
- comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig — DECLARES_METHOD → comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig.getColor (Runtime class dictionary)
- comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig — DECLARES_METHOD → comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig.getVisualPath (Runtime class dictionary)
- comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig — DECLARES_PROPERTY → comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig.overTerrainHeight (Runtime property descriptor)
- comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig — DECLARES_PROPERTY → comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig.size (Runtime property descriptor)
- comp7_core.comp7_dyn_objects_cache._SpawnPointsConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_core.comp7_dyn_objects_cache — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- comp7_core.comp7_dyn_objects_cache — IMPORTS → ArenaType (Runtime module namespace reference)
- comp7_core.comp7_dyn_objects_cache — IMPORTS → BigWorld (Runtime module namespace reference)
- comp7_core.comp7_dyn_objects_cache — IMPORTS → CGF (Runtime module namespace reference)
- comp7_core.comp7_dyn_objects_cache — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:58:24Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 35 relationships.
