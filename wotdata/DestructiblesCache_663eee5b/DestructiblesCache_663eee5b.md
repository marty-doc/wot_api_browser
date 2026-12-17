# DestructiblesCache runtime API

- Module: DestructiblesCache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:02Z
- Symbols: 78
- Resources: 0

## Runtime symbols

### DestructiblesCache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 74, 
  "attribute_names": [
    "CUSTOM_DESTRUCTIBLE_TAGS", 
    "DESTRUCTIBLES_CONFIG_FILE", 
    "DESTRUCTIBLES_EFFECTS_FILE", 
    "DESTRUCTIBLE_MATKIND", 
    "DESTR_STATE_NAME_DESTROYED", 
    "DESTR_STATE_NAME_FALLEN", 
    "DESTR_STATE_NAME_UNDAMAGED", 
    "DESTR_TYPE_FALLING_ATOM", 
    "DESTR_TYPE_FRAGILE", 
    "DESTR_TYPE_STRUCTURE", 
    "DESTR_TYPE_TREE", 
    "DestructiblesCache", 
    "EFFECT_MATERIALS", 
    "EFFECT_MATERIAL_INDEXES_BY_NAMES", 
    "EffectsList", 
    "FALLING_DESTRUCTIBLES_IGNORE_ANGLE", 
    "FALLING_DESTRUCTIBLES_IGNORE_SIN", 
    "GLOBAL_CHUNK_ID", 
    "IS_CELLAPP", 
    "IS_CLIENT", 
    "IS_DEVELOPMENT", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "Math", 
    "PI", 
    "RADIUS_FOR_LOCATION_AD", 
    "ResMgr", 
    "SEARCH_AD_RADIUS", 
    "SPT_MATKIND_SOLID", 
    "STATIC_OBSTACLE_ID", 
    "SoftException", 
    "TREE_TAG", 
    "_INV_CHUNK_RANGE", 
    "_parseFragileMaterialName", 
    "_parseMaterialName", 
    "_readAndMapEffect", 
    "_readDestructiblePhysicParams", 
    "_readDestructiblesEffects", 
    "_readEffectsTimeLine", 
    "_readFloatArray", 
    "_readIntArray", 
    "_readPreferredTiltDirections", 
    "_readProjectilePiercingPowerReduction", 
    "_readStringArray", 
    "absolute_import", 
    "areaDestructiblesPositionFromChunkID", 
    "chunkIDFromChunkIndexes", 
    "chunkIDFromChunkPosition", 
    "chunkIDFromPosition", 
    "chunkIndexesFromChunkID", 
    "chunkIndexesFromPosition", 
    "controllerPositionFromChunkID", 
    "decodeDestructibleModule", 
    "decodeFallenColumn", 
    "decodeFallenTree", 
    "decodeFragile", 
    "decodeUint16", 
    "encodeDestructibleModule", 
    "encodeFallenColumn", 
    "encodeFallenTree", 
    "encodeFragile", 
    "encodeUint16", 
    "intern", 
    "items", 
    "lfilter", 
    "lmap", 
    "math", 
    "packAngleToUint", 
    "print_function", 
    "round_py2_style_int", 
    "scaledDestructibleHealth", 
    "unpackAngleFromUint", 
    "viewitems"
  ]
}

### DestructiblesCache.DESTRUCTIBLES_CONFIG_FILE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### DestructiblesCache.DESTRUCTIBLES_EFFECTS_FILE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### DestructiblesCache.DESTRUCTIBLE_MATKIND

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DAMAGED_MAX", 
    "DAMAGED_MIN", 
    "MAX", 
    "MIN", 
    "NORMAL_MAX", 
    "NORMAL_MIN"
  ], 
  "bases": []
}

### DestructiblesCache.DESTR_STATE_NAME_DESTROYED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### DestructiblesCache.DESTR_STATE_NAME_FALLEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### DestructiblesCache.DESTR_STATE_NAME_UNDAMAGED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### DestructiblesCache.DESTR_TYPE_FALLING_ATOM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### DestructiblesCache.DESTR_TYPE_FRAGILE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### DestructiblesCache.DESTR_TYPE_STRUCTURE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### DestructiblesCache.DESTR_TYPE_TREE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### DestructiblesCache.DestructiblesCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_DestructiblesCache__readAchievementTag", 
    "_DestructiblesCache__readExplosive", 
    "_DestructiblesCache__readFallingAtom", 
    "_DestructiblesCache__readFragile", 
    "_DestructiblesCache__readStructure", 
    "_DestructiblesCache__readTree", 
    "getDescByFilename", 
    "getDescByID", 
    "getDescIDByFilename", 
    "getEffect", 
    "maxHpForShootingThrough", 
    "projectilePiercingPowerReduction", 
    "unitVehicleMass"
  ], 
  "bases": []
}

### DestructiblesCache.DestructiblesCache._DestructiblesCache__readAchievementTag

- Kind: method
- Signature: (self, section, desc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructiblesCache.DestructiblesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "section", 
      "desc"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/DestructiblesCache.py", 
    "first_line": 452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructiblesCache.DestructiblesCache._DestructiblesCache__readExplosive

- Kind: method
- Signature: (self, fragileSec, desc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructiblesCache.DestructiblesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fragileSec", 
      "desc"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/DestructiblesCache.py", 
    "first_line": 334, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructiblesCache.DestructiblesCache._DestructiblesCache__readFallingAtom

- Kind: method
- Signature: (self, fallingSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructiblesCache.DestructiblesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fallingSec"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/DestructiblesCache.py", 
    "first_line": 415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructiblesCache.DestructiblesCache._DestructiblesCache__readFragile

- Kind: method
- Signature: (self, fragileSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructiblesCache.DestructiblesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fragileSec"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/DestructiblesCache.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructiblesCache.DestructiblesCache._DestructiblesCache__readStructure

- Kind: method
- Signature: (self, structSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructiblesCache.DestructiblesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "structSec"
    ], 
    "code_flags": 81923, 
    "defaults": [], 
    "filename": "scripts/common/DestructiblesCache.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructiblesCache.DestructiblesCache._DestructiblesCache__readTree

- Kind: method
- Signature: (self, treeSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructiblesCache.DestructiblesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "treeSec"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/DestructiblesCache.py", 
    "first_line": 390, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructiblesCache.DestructiblesCache.getDescByFilename

- Kind: method
- Signature: (self, filename)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructiblesCache.DestructiblesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filename"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/DestructiblesCache.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructiblesCache.DestructiblesCache.getDescByID

- Kind: method
- Signature: (self, descID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructiblesCache.DestructiblesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descID"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/DestructiblesCache.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructiblesCache.DestructiblesCache.getDescIDByFilename

- Kind: method
- Signature: (self, filename)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructiblesCache.DestructiblesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "filename"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/DestructiblesCache.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructiblesCache.DestructiblesCache.getEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructiblesCache.DestructiblesCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "effectName", 
      "effectCategory", 
      "needLogErrors"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/DestructiblesCache.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructiblesCache.DestructiblesCache.maxHpForShootingThrough

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DestructiblesCache.DestructiblesCache"
}

### DestructiblesCache.DestructiblesCache.projectilePiercingPowerReduction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DestructiblesCache.DestructiblesCache"
}

### DestructiblesCache.DestructiblesCache.unitVehicleMass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DestructiblesCache.DestructiblesCache"
}

### DestructiblesCache.FALLING_DESTRUCTIBLES_IGNORE_ANGLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### DestructiblesCache.FALLING_DESTRUCTIBLES_IGNORE_SIN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### DestructiblesCache.GLOBAL_CHUNK_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### DestructiblesCache.IS_CELLAPP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### DestructiblesCache.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### DestructiblesCache.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### DestructiblesCache.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructiblesCache.LOG_ERROR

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

### DestructiblesCache.LOG_WARNING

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

### DestructiblesCache.PI

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### DestructiblesCache.RADIUS_FOR_LOCATION_AD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### DestructiblesCache.SEARCH_AD_RADIUS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### DestructiblesCache.SPT_MATKIND_SOLID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### DestructiblesCache.STATIC_OBSTACLE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### DestructiblesCache.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### DestructiblesCache.TREE_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### DestructiblesCache._INV_CHUNK_RANGE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### DestructiblesCache._parseFragileMaterialName

- Kind: function
- Signature: (matName, filename)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "matName", 
      "filename"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/DestructiblesCache.py", 
    "first_line": 484, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructiblesCache._parseMaterialName

- Kind: function
- Signature: (matName, filename)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "matName", 
      "filename"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/DestructiblesCache.py", 
    "first_line": 498, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructiblesCache._readAndMapEffect

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "cfg", 
      "sec", 
      "effectKey", 
      "effects", 
      "destrFilename", 
      "needLogErrors"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/DestructiblesCache.py", 
    "first_line": 516, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructiblesCache._readDestructiblePhysicParams

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "section"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/DestructiblesCache.py", 
    "first_line": 572, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructiblesCache._readDestructiblesEffects

- Kind: function
- Signature: (sec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "sec"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/DestructiblesCache.py", 
    "first_line": 539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructiblesCache._readEffectsTimeLine

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "section"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/DestructiblesCache.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructiblesCache._readFloatArray

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sec", 
      "count"
    ], 
    "code_flags": 81987, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/DestructiblesCache.py", 
    "first_line": 629, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructiblesCache._readIntArray

- Kind: function
- Signature: (sec, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sec", 
      "count"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/DestructiblesCache.py", 
    "first_line": 638, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructiblesCache._readPreferredTiltDirections

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "section"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/DestructiblesCache.py", 
    "first_line": 590, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructiblesCache._readProjectilePiercingPowerReduction

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "section"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/DestructiblesCache.py", 
    "first_line": 610, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructiblesCache._readStringArray

- Kind: function
- Signature: (sec, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sec", 
      "count"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/DestructiblesCache.py", 
    "first_line": 647, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructiblesCache.areaDestructiblesPositionFromChunkID

- Kind: function
- Signature: (chunkID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "chunkID"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/DestructiblesCache.py", 
    "first_line": 701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructiblesCache.chunkIDFromChunkIndexes

- Kind: function
- Signature: (gridX, gridZ)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "gridX", 
      "gridZ"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/DestructiblesCache.py", 
    "first_line": 691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructiblesCache.chunkIDFromChunkPosition

- Kind: function
- Signature: (position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "position"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/DestructiblesCache.py", 
    "first_line": 664, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructiblesCache.chunkIDFromPosition

- Kind: function
- Signature: (position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "position"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/DestructiblesCache.py", 
    "first_line": 686, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructiblesCache.chunkIndexesFromChunkID

- Kind: function
- Signature: (id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "id"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/DestructiblesCache.py", 
    "first_line": 696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructiblesCache.chunkIndexesFromPosition

- Kind: function
- Signature: (position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "position"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/DestructiblesCache.py", 
    "first_line": 679, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructiblesCache.controllerPositionFromChunkID

- Kind: function
- Signature: (chunkID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "chunkID"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/DestructiblesCache.py", 
    "first_line": 671, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructiblesCache.decodeDestructibleModule

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/DestructiblesCache.py", 
    "first_line": 734, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructiblesCache.decodeFallenColumn

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/DestructiblesCache.py", 
    "first_line": 761, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructiblesCache.decodeFallenTree

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/DestructiblesCache.py", 
    "first_line": 780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructiblesCache.decodeFragile

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/DestructiblesCache.py", 
    "first_line": 746, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructiblesCache.decodeUint16

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "data"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/DestructiblesCache.py", 
    "first_line": 721, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructiblesCache.encodeDestructibleModule

- Kind: function
- Signature: (destrID, matKind, isShotDamage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "destrID", 
      "matKind", 
      "isShotDamage"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/DestructiblesCache.py", 
    "first_line": 727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructiblesCache.encodeFallenColumn

- Kind: function
- Signature: (destrID, fallYaw, fallSpeed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "destrID", 
      "fallYaw", 
      "fallSpeed"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/DestructiblesCache.py", 
    "first_line": 753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructiblesCache.encodeFallenTree

- Kind: function
- Signature: (destrID, fallYaw, fallPitchConstr, fallSpeed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "destrID", 
      "fallYaw", 
      "fallPitchConstr", 
      "fallSpeed"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/DestructiblesCache.py", 
    "first_line": 772, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructiblesCache.encodeFragile

- Kind: function
- Signature: (destrID, isShotDamage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "destrID", 
      "isShotDamage"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/DestructiblesCache.py", 
    "first_line": 739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructiblesCache.encodeUint16

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "value"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/DestructiblesCache.py", 
    "first_line": 713, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructiblesCache.intern

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

intern(string) -> string

``Intern'' the given string.  This enters the string in the (global)
table of interned strings whose purpose is to speed up dictionary lookups.
Return the string itself or the previously interned string object with the
same value.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "intern(string) -> string\n\n``Intern'' the given string.  This enters the string in the (global)\ntable of interned strings whose purpose is to speed up dictionary lookups.\nReturn the string itself or the previously interned string object with the\nsame value.", 
    "kind": "native_callable"
  }
}

### DestructiblesCache.lfilter

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

filter(function or None, iterable) -> list, string or tuple

Return a sequence yielding those items of iterable for which function(item)
is true. If function is None, return the items that are true.
If iterable is a string or a tuple, the result also has that type; otherwise
it is always a list.

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "filter(function or None, iterable) -> list, string or tuple\n\nReturn a sequence yielding those items of iterable for which function(item)\nis true. If function is None, return the items that are true.\nIf iterable is a string or a tuple, the result also has that type; otherwise\nit is always a list.", 
    "kind": "native_callable"
  }
}

### DestructiblesCache.lmap

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "map(function, sequence[, sequence, ...]) -> list\n\nReturn a list of the results of applying the function to the items of\nthe argument sequence(s).  If more than one sequence is given, the\nfunction is called with an argument list consisting of the corresponding\nitem of each sequence, substituting None for missing values when not all\nsequences have the same length.  If the function is None, return a list of\nthe items of the sequence (or a list of tuples if more than one sequence).", 
    "kind": "native_callable"
  }
}

### DestructiblesCache.packAngleToUint

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

packAngleToUint(arg0: float, arg1: int) -> int


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "packAngleToUint(arg0: float, arg1: int) -> int\n", 
    "kind": "native_callable"
  }
}

### DestructiblesCache.round_py2_style_int

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "number"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/math_common.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructiblesCache.scaledDestructibleHealth

- Kind: function
- Signature: (scale, refHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "scale", 
      "refHealth"
    ], 
    "code_flags": 81987, 
    "defaults": [], 
    "filename": "scripts/common/DestructiblesCache.py", 
    "first_line": 657, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DestructiblesCache.unpackAngleFromUint

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

unpackAngleFromUint(arg0: int, arg1: int) -> float


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "unpackAngleFromUint(arg0: int, arg1: int) -> float\n", 
    "kind": "native_callable"
  }
}

### DestructiblesCache.viewitems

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

- DestructiblesCache.DestructiblesCache — DECLARES_METHOD → DestructiblesCache.DestructiblesCache._DestructiblesCache__readAchievementTag (Runtime class dictionary)
- DestructiblesCache.DestructiblesCache — DECLARES_METHOD → DestructiblesCache.DestructiblesCache._DestructiblesCache__readExplosive (Runtime class dictionary)
- DestructiblesCache.DestructiblesCache — DECLARES_METHOD → DestructiblesCache.DestructiblesCache._DestructiblesCache__readFallingAtom (Runtime class dictionary)
- DestructiblesCache.DestructiblesCache — DECLARES_METHOD → DestructiblesCache.DestructiblesCache._DestructiblesCache__readFragile (Runtime class dictionary)
- DestructiblesCache.DestructiblesCache — DECLARES_METHOD → DestructiblesCache.DestructiblesCache._DestructiblesCache__readStructure (Runtime class dictionary)
- DestructiblesCache.DestructiblesCache — DECLARES_METHOD → DestructiblesCache.DestructiblesCache._DestructiblesCache__readTree (Runtime class dictionary)
- DestructiblesCache.DestructiblesCache — DECLARES_METHOD → DestructiblesCache.DestructiblesCache.getDescByFilename (Runtime class dictionary)
- DestructiblesCache.DestructiblesCache — DECLARES_METHOD → DestructiblesCache.DestructiblesCache.getDescByID (Runtime class dictionary)
- DestructiblesCache.DestructiblesCache — DECLARES_METHOD → DestructiblesCache.DestructiblesCache.getDescIDByFilename (Runtime class dictionary)
- DestructiblesCache.DestructiblesCache — DECLARES_METHOD → DestructiblesCache.DestructiblesCache.getEffect (Runtime class dictionary)
- DestructiblesCache.DestructiblesCache — DECLARES_PROPERTY → DestructiblesCache.DestructiblesCache.maxHpForShootingThrough (Runtime property descriptor)
- DestructiblesCache.DestructiblesCache — DECLARES_PROPERTY → DestructiblesCache.DestructiblesCache.projectilePiercingPowerReduction (Runtime property descriptor)
- DestructiblesCache.DestructiblesCache — DECLARES_PROPERTY → DestructiblesCache.DestructiblesCache.unitVehicleMass (Runtime property descriptor)
- DestructiblesCache.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- DestructiblesCache — IMPORTS → Math (Runtime module namespace reference)
- DestructiblesCache — IMPORTS → ResMgr (Runtime module namespace reference)
- DestructiblesCache — IMPORTS → helpers.EffectsList (Runtime module namespace reference)
- DestructiblesCache — IMPORTS → items (Runtime module namespace reference)
- DestructiblesCache — IMPORTS → math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:02Z | runtime_introspection | Read-only REPL inventory: 78 symbols and 19 relationships.
