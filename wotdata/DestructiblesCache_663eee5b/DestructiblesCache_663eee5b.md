# DestructiblesCache runtime API

- Module: DestructiblesCache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:16:57Z
- Symbols: 78
- Resources: 0

## Runtime symbols

### DestructiblesCache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 80, 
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
  "attribute_count": 8, 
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
  "attribute_count": 16, 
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
  "owner_class": "DestructiblesCache.DestructiblesCache"
}

### DestructiblesCache.DestructiblesCache._DestructiblesCache__readExplosive

- Kind: method
- Signature: (self, fragileSec, desc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructiblesCache.DestructiblesCache"
}

### DestructiblesCache.DestructiblesCache._DestructiblesCache__readFallingAtom

- Kind: method
- Signature: (self, fallingSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructiblesCache.DestructiblesCache"
}

### DestructiblesCache.DestructiblesCache._DestructiblesCache__readFragile

- Kind: method
- Signature: (self, fragileSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructiblesCache.DestructiblesCache"
}

### DestructiblesCache.DestructiblesCache._DestructiblesCache__readStructure

- Kind: method
- Signature: (self, structSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructiblesCache.DestructiblesCache"
}

### DestructiblesCache.DestructiblesCache._DestructiblesCache__readTree

- Kind: method
- Signature: (self, treeSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructiblesCache.DestructiblesCache"
}

### DestructiblesCache.DestructiblesCache.getDescByFilename

- Kind: method
- Signature: (self, filename)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructiblesCache.DestructiblesCache"
}

### DestructiblesCache.DestructiblesCache.getDescByID

- Kind: method
- Signature: (self, descID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructiblesCache.DestructiblesCache"
}

### DestructiblesCache.DestructiblesCache.getDescIDByFilename

- Kind: method
- Signature: (self, filename)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructiblesCache.DestructiblesCache"
}

### DestructiblesCache.DestructiblesCache.getEffect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DestructiblesCache.DestructiblesCache"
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
  "callable": true
}

### DestructiblesCache.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DestructiblesCache.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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
  "attribute_count": 3, 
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
  "callable": true
}

### DestructiblesCache._parseMaterialName

- Kind: function
- Signature: (matName, filename)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DestructiblesCache._readAndMapEffect

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DestructiblesCache._readDestructiblePhysicParams

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DestructiblesCache._readDestructiblesEffects

- Kind: function
- Signature: (sec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DestructiblesCache._readEffectsTimeLine

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DestructiblesCache._readFloatArray

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DestructiblesCache._readIntArray

- Kind: function
- Signature: (sec, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DestructiblesCache._readPreferredTiltDirections

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DestructiblesCache._readProjectilePiercingPowerReduction

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DestructiblesCache._readStringArray

- Kind: function
- Signature: (sec, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DestructiblesCache.areaDestructiblesPositionFromChunkID

- Kind: function
- Signature: (chunkID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DestructiblesCache.chunkIDFromChunkIndexes

- Kind: function
- Signature: (gridX, gridZ)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DestructiblesCache.chunkIDFromChunkPosition

- Kind: function
- Signature: (position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DestructiblesCache.chunkIDFromPosition

- Kind: function
- Signature: (position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DestructiblesCache.chunkIndexesFromChunkID

- Kind: function
- Signature: (id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DestructiblesCache.chunkIndexesFromPosition

- Kind: function
- Signature: (position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DestructiblesCache.controllerPositionFromChunkID

- Kind: function
- Signature: (chunkID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DestructiblesCache.decodeDestructibleModule

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DestructiblesCache.decodeFallenColumn

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DestructiblesCache.decodeFallenTree

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DestructiblesCache.decodeFragile

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DestructiblesCache.decodeUint16

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DestructiblesCache.encodeDestructibleModule

- Kind: function
- Signature: (destrID, matKind, isShotDamage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DestructiblesCache.encodeFallenColumn

- Kind: function
- Signature: (destrID, fallYaw, fallSpeed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DestructiblesCache.encodeFallenTree

- Kind: function
- Signature: (destrID, fallYaw, fallPitchConstr, fallSpeed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DestructiblesCache.encodeFragile

- Kind: function
- Signature: (destrID, isShotDamage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DestructiblesCache.encodeUint16

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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
  "callable": true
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
  "callable": true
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
  "callable": true
}

### DestructiblesCache.packAngleToUint

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

packAngleToUint(arg0: float, arg1: int) -> int


Attributes JSON:
{
  "callable": true
}

### DestructiblesCache.round_py2_style_int

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DestructiblesCache.scaledDestructibleHealth

- Kind: function
- Signature: (scale, refHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DestructiblesCache.unpackAngleFromUint

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

unpackAngleFromUint(arg0: int, arg1: int) -> float


Attributes JSON:
{
  "callable": true
}

### DestructiblesCache.viewitems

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

- 2026-12-12T22:40:10Z | runtime_introspection | Read-only REPL inventory: 78 symbols and 19 relationships.
