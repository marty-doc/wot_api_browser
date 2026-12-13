# ArenaType runtime API

- Module: ArenaType
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:11Z
- Symbols: 119
- Resources: 0

## Runtime symbols

### ArenaType

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 114, 
  "attribute_names": [
    "ARENA_BONUS_TYPE_IDS", 
    "ARENA_GAMEPLAY_IDS", 
    "ARENA_GAMEPLAY_NAMES", 
    "ARENA_TYPE_XML_PATH", 
    "ASPECT", 
    "AXIS_ALIGNED_DIRECTION", 
    "ArenaType", 
    "CAMOUFLAGE_KINDS", 
    "CHAT_COMMAND_FLAGS", 
    "Dict", 
    "DictObj", 
    "EpicSectorGrid", 
    "EpicSectorSettings", 
    "FrontLinesAlgorithmSettings", 
    "FrontLinesGeometrySettings", 
    "GeometryType", 
    "IS_BASEAPP", 
    "IS_BOT", 
    "IS_CELLAPP", 
    "IS_CLIENT", 
    "IS_WEB", 
    "LOG_CURRENT_EXCEPTION", 
    "MinimapLayerType", 
    "OvertimeMechanicSettings", 
    "PICKLER_PROTOCOL_METHODS", 
    "ReconSettings", 
    "RecoveryMechanicSettings", 
    "ResMgr", 
    "SectorProtectionZoneSettings", 
    "SectorSettings", 
    "SoftException", 
    "SpaceVisibilityFlags", 
    "SpaceVisibilityFlagsFactory", 
    "TEAMS_IN_ARENA", 
    "Vector2", 
    "VisualScriptTag", 
    "WGPickleSerializer", 
    "_BonusTypeOverridesMixin", 
    "_CacheSerializer", 
    "_DEFAULT_XML", 
    "_DroneSettingHolder", 
    "_LIST_XML", 
    "_readBoundingBox", 
    "_readCache", 
    "_readFloat", 
    "_readFloatArray", 
    "_readInt", 
    "_readString", 
    "_readVisualScript", 
    "_readVisualScriptSection", 
    "_xml", 
    "absolute_import", 
    "buildArenaTypeID", 
    "defaultdict", 
    "division", 
    "g_cache", 
    "g_gameplayNames", 
    "g_gameplaysMask", 
    "g_geometryCache", 
    "g_geometryNamesToIDs", 
    "g_spaceCache", 
    "getCompositeVisibilityMask", 
    "getGameplayIDForName", 
    "getGameplayIDsForMask", 
    "getGameplayName", 
    "getGameplaysMask", 
    "getVisibilityMask", 
    "i18n", 
    "init", 
    "os", 
    "parseTypeID", 
    "partial", 
    "pdc", 
    "readVisualScriptSection", 
    "viewitems", 
    "viewvalues", 
    "xrange"
  ]
}

### ArenaType.ARENA_TYPE_XML_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### ArenaType.ASPECT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CLIENT", 
    "HANGAR", 
    "SERVER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ArenaType.AXIS_ALIGNED_DIRECTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "FROM_NAME", 
    "MINUS_X", 
    "MINUS_Z", 
    "OPPOSITE", 
    "PLUS_X", 
    "PLUS_Z", 
    "RANGE", 
    "TO_COORDINATES", 
    "_AXIS_ALIGNED_DIRECTION__getBoundingBoxSegmentByDirectionInternal", 
    "getBoundingBoxSegmentByDirection", 
    "getBoundingBoxSegmentByDirection3D", 
    "toVector"
  ], 
  "bases": []
}

### ArenaType.AXIS_ALIGNED_DIRECTION._AXIS_ALIGNED_DIRECTION__getBoundingBoxSegmentByDirectionInternal

- Kind: method
- Signature: (bounds, direction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaType.AXIS_ALIGNED_DIRECTION"
}

### ArenaType.AXIS_ALIGNED_DIRECTION.getBoundingBoxSegmentByDirection

- Kind: method
- Signature: (bounds, dir)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaType.AXIS_ALIGNED_DIRECTION"
}

### ArenaType.AXIS_ALIGNED_DIRECTION.getBoundingBoxSegmentByDirection3D

- Kind: method
- Signature: (bounds, dir)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaType.AXIS_ALIGNED_DIRECTION"
}

### ArenaType.AXIS_ALIGNED_DIRECTION.toVector

- Kind: method
- Signature: (direction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaType.AXIS_ALIGNED_DIRECTION"
}

### ArenaType.ArenaType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "ArenaType._BonusTypeOverridesMixin"
  ]
}

### ArenaType.CHAT_COMMAND_FLAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "EPIC_BATTLE_COMMANDS", 
    "FLAG_BY_NAME", 
    "NAMES"
  ], 
  "bases": []
}

### ArenaType.Dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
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

### ArenaType.DictObj

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.dict"
  ]
}

### ArenaType.EpicSectorGrid

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### ArenaType.EpicSectorSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### ArenaType.FrontLinesAlgorithmSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_readFloats", 
    "_readInts", 
    "_readXmlSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ArenaType.FrontLinesAlgorithmSettings._readFloats

- Kind: method
- Signature: (self, section, *names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaType.FrontLinesAlgorithmSettings"
}

### ArenaType.FrontLinesAlgorithmSettings._readInts

- Kind: method
- Signature: (self, section, *names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaType.FrontLinesAlgorithmSettings"
}

### ArenaType.FrontLinesAlgorithmSettings._readXmlSettings

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaType.FrontLinesAlgorithmSettings"
}

### ArenaType.FrontLinesGeometrySettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_readXmlFronts"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ArenaType.FrontLinesGeometrySettings._readXmlFronts

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaType.FrontLinesGeometrySettings"
}

### ArenaType.GeometryType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "ArenaType._BonusTypeOverridesMixin"
  ]
}

### ArenaType.IS_BASEAPP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### ArenaType.IS_BOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### ArenaType.IS_CELLAPP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### ArenaType.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### ArenaType.IS_WEB

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### ArenaType.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ArenaType.MinimapLayerType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALERT", 
    "ALL", 
    "BASE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ArenaType.OvertimeMechanicSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_readInts", 
    "_readXmlSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ArenaType.OvertimeMechanicSettings._readInts

- Kind: method
- Signature: (self, section, *names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaType.OvertimeMechanicSettings"
}

### ArenaType.OvertimeMechanicSettings._readXmlSettings

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaType.OvertimeMechanicSettings"
}

### ArenaType.ReconSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_readXmlReconFlyDirections"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ArenaType.ReconSettings._readXmlReconFlyDirections

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaType.ReconSettings"
}

### ArenaType.RecoveryMechanicSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_readInts", 
    "_readXmlSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ArenaType.RecoveryMechanicSettings._readInts

- Kind: method
- Signature: (self, section, *names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaType.RecoveryMechanicSettings"
}

### ArenaType.RecoveryMechanicSettings._readXmlSettings

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaType.RecoveryMechanicSettings"
}

### ArenaType.ResMgr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "addToCache", 
    "findFirstPathOccurrence", 
    "isInCache", 
    "openSection", 
    "purge"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ArenaType.ResMgr.addToCache

- Kind: method
- Signature: (ftPath, xml)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaType.ResMgr"
}

### ArenaType.ResMgr.findFirstPathOccurrence

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaType.ResMgr"
}

### ArenaType.ResMgr.isInCache

- Kind: method
- Signature: (filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaType.ResMgr"
}

### ArenaType.ResMgr.openSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaType.ResMgr"
}

### ArenaType.ResMgr.purge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaType.ResMgr"
}

### ArenaType.SectorProtectionZoneSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### ArenaType.SectorSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### ArenaType.SoftException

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

### ArenaType.SpaceVisibilityFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "FLAGS_CONFIG_SECTION", 
    "_CONFIG_DIRECTORY", 
    "_CONFIG_FILE", 
    "_ERROR_BIT_INDEX", 
    "_HANGAR_CONFIG_SECTION", 
    "_SERVER_FLAGS_NUMBER", 
    "_SpaceVisibilityFlags__formMapping", 
    "_SpaceVisibilityFlags__formSettingPath", 
    "_SpaceVisibilityFlags__isHangarSpace", 
    "getMaskForGameplayID", 
    "getMaskForGameplayIDs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ArenaType.SpaceVisibilityFlags._SpaceVisibilityFlags__formMapping

- Kind: method
- Signature: (self, flagsSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaType.SpaceVisibilityFlags"
}

### ArenaType.SpaceVisibilityFlags._SpaceVisibilityFlags__formSettingPath

- Kind: method
- Signature: (geometryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaType.SpaceVisibilityFlags"
}

### ArenaType.SpaceVisibilityFlags._SpaceVisibilityFlags__isHangarSpace

- Kind: method
- Signature: (settingsSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaType.SpaceVisibilityFlags"
}

### ArenaType.SpaceVisibilityFlags.getMaskForGameplayID

- Kind: method
- Signature: (self, gameplayID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaType.SpaceVisibilityFlags"
}

### ArenaType.SpaceVisibilityFlags.getMaskForGameplayIDs

- Kind: method
- Signature: (self, gameplayIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaType.SpaceVisibilityFlags"
}

### ArenaType.SpaceVisibilityFlagsFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_g_cache", 
    "create"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ArenaType.SpaceVisibilityFlagsFactory.create

- Kind: method
- Signature: (geometryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaType.SpaceVisibilityFlagsFactory"
}

### ArenaType.TEAMS_IN_ARENA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ANY_TEAM", 
    "MAX_TEAMS", 
    "MIN_TEAMS"
  ], 
  "bases": []
}

### ArenaType.Vector2

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isReference", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### ArenaType.Vector2.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "ArenaType.Vector2"
}

### ArenaType.Vector2.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector2, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "ArenaType.Vector2"
}

### ArenaType.Vector2.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "ArenaType.Vector2"
}

### ArenaType.Vector2.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "ArenaType.Vector2"
}

### ArenaType.Vector2.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector2, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "ArenaType.Vector2"
}

### ArenaType.Vector2.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "ArenaType.Vector2"
}

### ArenaType.Vector2.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "ArenaType.Vector2"
}

### ArenaType.Vector2.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector2) -> Vector2


Attributes JSON:
{
  "owner_class": "ArenaType.Vector2"
}

### ArenaType.Vector2.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaType.Vector2"
}

### ArenaType.Vector2.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaType.Vector2"
}

### ArenaType.Vector2.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ArenaType.Vector2"
}

### ArenaType.Vector2.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector2) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "ArenaType.Vector2"
}

### ArenaType.Vector2.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector2) -> None


Attributes JSON:
{
  "owner_class": "ArenaType.Vector2"
}

### ArenaType.Vector2.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector2, arg0: float) -> Vector2

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "ArenaType.Vector2"
}

### ArenaType.Vector2.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector2, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "ArenaType.Vector2"
}

### ArenaType.Vector2.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "ArenaType.Vector2"
}

### ArenaType.Vector2.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector2, arg0: Vector2) -> bool


Attributes JSON:
{
  "owner_class": "ArenaType.Vector2"
}

### ArenaType.Vector2.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "ArenaType.Vector2"
}

### ArenaType.Vector2.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector2) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "ArenaType.Vector2"
}

### ArenaType.Vector2.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "ArenaType.Vector2"
}

### ArenaType.Vector2.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "ArenaType.Vector2"
}

### ArenaType.VisualScriptTag

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### ArenaType.WGPickleSerializer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "deserialize", 
    "rollbackSideEffects", 
    "serialize"
  ], 
  "bases": [
    "persistent_data_cache_common.serializers.ISerializer"
  ]
}

### ArenaType.WGPickleSerializer.deserialize

- Kind: method
- Signature: (self, serializedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaType.WGPickleSerializer"
}

### ArenaType.WGPickleSerializer.rollbackSideEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaType.WGPickleSerializer"
}

### ArenaType.WGPickleSerializer.serialize

- Kind: method
- Signature: (self, rawData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaType.WGPickleSerializer"
}

### ArenaType._BonusTypeOverridesMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "setBonusTypeCfg", 
    "useBonusTypeOverrides"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ArenaType._BonusTypeOverridesMixin.setBonusTypeCfg

- Kind: method
- Signature: (self, cfg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaType._BonusTypeOverridesMixin"
}

### ArenaType._BonusTypeOverridesMixin.useBonusTypeOverrides

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaType._BonusTypeOverridesMixin"
}

### ArenaType._CacheSerializer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "deserialize", 
    "rollbackSideEffects"
  ], 
  "bases": [
    "persistent_data_cache_common.serializers.WGPickleSerializer"
  ]
}

### ArenaType._CacheSerializer.deserialize

- Kind: method
- Signature: (self, serializedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaType._CacheSerializer"
}

### ArenaType._CacheSerializer.rollbackSideEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaType._CacheSerializer"
}

### ArenaType._DEFAULT_XML

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### ArenaType._DroneSettingHolder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "getDefault", 
    "getSpecificItemsCount", 
    "getValue", 
    "setDefault", 
    "setValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ArenaType._DroneSettingHolder.getDefault

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaType._DroneSettingHolder"
}

### ArenaType._DroneSettingHolder.getSpecificItemsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaType._DroneSettingHolder"
}

### ArenaType._DroneSettingHolder.getValue

- Kind: method
- Signature: (self, arenaTypeLabel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaType._DroneSettingHolder"
}

### ArenaType._DroneSettingHolder.setDefault

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaType._DroneSettingHolder"
}

### ArenaType._DroneSettingHolder.setValue

- Kind: method
- Signature: (self, arenaTypeLabel, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ArenaType._DroneSettingHolder"
}

### ArenaType._LIST_XML

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### ArenaType._readBoundingBox

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ArenaType._readCache

- Kind: function
- Signature: (isFullCache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ArenaType._readFloat

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ArenaType._readFloatArray

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ArenaType._readInt

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ArenaType._readString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ArenaType._readVisualScript

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ArenaType._readVisualScriptSection

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ArenaType.buildArenaTypeID

- Kind: function
- Signature: (gameplayID, geometryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ArenaType.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### ArenaType.g_gameplaysMask

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### ArenaType.getCompositeVisibilityMask

- Kind: function
- Signature: (geometryID, gameplayIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ArenaType.getGameplayIDForName

- Kind: function
- Signature: (gameplayName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ArenaType.getGameplayIDsForMask

- Kind: function
- Signature: (gameplaysMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ArenaType.getGameplayName

- Kind: function
- Signature: (gameplayID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ArenaType.getGameplaysMask

- Kind: function
- Signature: (gameplayNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ArenaType.getVisibilityMask

- Kind: function
- Signature: (typeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ArenaType.init

- Kind: function
- Signature: (isFullCache=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ArenaType.parseTypeID

- Kind: function
- Signature: (typeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ArenaType.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ArenaType.readVisualScriptSection

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ArenaType.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ArenaType.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ArenaType.xrange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- ArenaType.ASPECT — INHERITS → __builtin__.object (Runtime class __bases__)
- ArenaType.AXIS_ALIGNED_DIRECTION — DECLARES_METHOD → ArenaType.AXIS_ALIGNED_DIRECTION._AXIS_ALIGNED_DIRECTION__getBoundingBoxSegmentByDirectionInternal (Runtime class dictionary)
- ArenaType.AXIS_ALIGNED_DIRECTION — DECLARES_METHOD → ArenaType.AXIS_ALIGNED_DIRECTION.getBoundingBoxSegmentByDirection (Runtime class dictionary)
- ArenaType.AXIS_ALIGNED_DIRECTION — DECLARES_METHOD → ArenaType.AXIS_ALIGNED_DIRECTION.getBoundingBoxSegmentByDirection3D (Runtime class dictionary)
- ArenaType.AXIS_ALIGNED_DIRECTION — DECLARES_METHOD → ArenaType.AXIS_ALIGNED_DIRECTION.toVector (Runtime class dictionary)
- ArenaType.ArenaType — INHERITS → ArenaType._BonusTypeOverridesMixin (Runtime class __bases__)
- ArenaType.DictObj — INHERITS → __builtin__.dict (Runtime class __bases__)
- ArenaType.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- ArenaType.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- ArenaType.EpicSectorGrid — INHERITS → __builtin__.object (Runtime class __bases__)
- ArenaType.EpicSectorSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- ArenaType.FrontLinesAlgorithmSettings — DECLARES_METHOD → ArenaType.FrontLinesAlgorithmSettings._readFloats (Runtime class dictionary)
- ArenaType.FrontLinesAlgorithmSettings — DECLARES_METHOD → ArenaType.FrontLinesAlgorithmSettings._readInts (Runtime class dictionary)
- ArenaType.FrontLinesAlgorithmSettings — DECLARES_METHOD → ArenaType.FrontLinesAlgorithmSettings._readXmlSettings (Runtime class dictionary)
- ArenaType.FrontLinesAlgorithmSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- ArenaType.FrontLinesGeometrySettings — DECLARES_METHOD → ArenaType.FrontLinesGeometrySettings._readXmlFronts (Runtime class dictionary)
- ArenaType.FrontLinesGeometrySettings — INHERITS → __builtin__.object (Runtime class __bases__)
- ArenaType.GeometryType — INHERITS → ArenaType._BonusTypeOverridesMixin (Runtime class __bases__)
- ArenaType.MinimapLayerType — INHERITS → __builtin__.object (Runtime class __bases__)
- ArenaType.OvertimeMechanicSettings — DECLARES_METHOD → ArenaType.OvertimeMechanicSettings._readInts (Runtime class dictionary)
- ArenaType.OvertimeMechanicSettings — DECLARES_METHOD → ArenaType.OvertimeMechanicSettings._readXmlSettings (Runtime class dictionary)
- ArenaType.OvertimeMechanicSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- ArenaType.ReconSettings — DECLARES_METHOD → ArenaType.ReconSettings._readXmlReconFlyDirections (Runtime class dictionary)
- ArenaType.ReconSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- ArenaType.RecoveryMechanicSettings — DECLARES_METHOD → ArenaType.RecoveryMechanicSettings._readInts (Runtime class dictionary)
- ArenaType.RecoveryMechanicSettings — DECLARES_METHOD → ArenaType.RecoveryMechanicSettings._readXmlSettings (Runtime class dictionary)
- ArenaType.RecoveryMechanicSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- ArenaType.ResMgr — DECLARES_METHOD → ArenaType.ResMgr.addToCache (Runtime class dictionary)
- ArenaType.ResMgr — DECLARES_METHOD → ArenaType.ResMgr.findFirstPathOccurrence (Runtime class dictionary)
- ArenaType.ResMgr — DECLARES_METHOD → ArenaType.ResMgr.isInCache (Runtime class dictionary)
- ArenaType.ResMgr — DECLARES_METHOD → ArenaType.ResMgr.openSection (Runtime class dictionary)
- ArenaType.ResMgr — DECLARES_METHOD → ArenaType.ResMgr.purge (Runtime class dictionary)
- ArenaType.ResMgr — INHERITS → __builtin__.object (Runtime class __bases__)
- ArenaType.SectorProtectionZoneSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- ArenaType.SectorSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- ArenaType.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- ArenaType.SpaceVisibilityFlagsFactory — DECLARES_METHOD → ArenaType.SpaceVisibilityFlagsFactory.create (Runtime class dictionary)
- ArenaType.SpaceVisibilityFlagsFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- ArenaType.SpaceVisibilityFlags — DECLARES_METHOD → ArenaType.SpaceVisibilityFlags._SpaceVisibilityFlags__formMapping (Runtime class dictionary)
- ArenaType.SpaceVisibilityFlags — DECLARES_METHOD → ArenaType.SpaceVisibilityFlags._SpaceVisibilityFlags__formSettingPath (Runtime class dictionary)
- ArenaType.SpaceVisibilityFlags — DECLARES_METHOD → ArenaType.SpaceVisibilityFlags._SpaceVisibilityFlags__isHangarSpace (Runtime class dictionary)
- ArenaType.SpaceVisibilityFlags — DECLARES_METHOD → ArenaType.SpaceVisibilityFlags.getMaskForGameplayID (Runtime class dictionary)
- ArenaType.SpaceVisibilityFlags — DECLARES_METHOD → ArenaType.SpaceVisibilityFlags.getMaskForGameplayIDs (Runtime class dictionary)
- ArenaType.SpaceVisibilityFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- ArenaType.Vector2 — DECLARES_METHOD → ArenaType.Vector2.angle (Runtime class dictionary)
- ArenaType.Vector2 — DECLARES_METHOD → ArenaType.Vector2.cross2D (Runtime class dictionary)
- ArenaType.Vector2 — DECLARES_METHOD → ArenaType.Vector2.distSqrTo (Runtime class dictionary)
- ArenaType.Vector2 — DECLARES_METHOD → ArenaType.Vector2.distTo (Runtime class dictionary)
- ArenaType.Vector2 — DECLARES_METHOD → ArenaType.Vector2.dot (Runtime class dictionary)
- ArenaType.Vector2 — DECLARES_METHOD → ArenaType.Vector2.flatDistSqrTo (Runtime class dictionary)
- ArenaType.Vector2 — DECLARES_METHOD → ArenaType.Vector2.flatDistTo (Runtime class dictionary)
- ArenaType.Vector2 — DECLARES_METHOD → ArenaType.Vector2.getVector (Runtime class dictionary)
- ArenaType.Vector2 — DECLARES_METHOD → ArenaType.Vector2.list (Runtime class dictionary)
- ArenaType.Vector2 — DECLARES_METHOD → ArenaType.Vector2.normalise (Runtime class dictionary)
- ArenaType.Vector2 — DECLARES_METHOD → ArenaType.Vector2.scale (Runtime class dictionary)
- ArenaType.Vector2 — DECLARES_METHOD → ArenaType.Vector2.set (Runtime class dictionary)
- ArenaType.Vector2 — DECLARES_METHOD → ArenaType.Vector2.setPitchYaw (Runtime class dictionary)
- ArenaType.Vector2 — DECLARES_METHOD → ArenaType.Vector2.setVector (Runtime class dictionary)
- ArenaType.Vector2 — DECLARES_METHOD → ArenaType.Vector2.signedAngle (Runtime class dictionary)
- ArenaType.Vector2 — DECLARES_METHOD → ArenaType.Vector2.tuple (Runtime class dictionary)
- ArenaType.Vector2 — DECLARES_PROPERTY → ArenaType.Vector2.isReference (Runtime property descriptor)
- ArenaType.Vector2 — DECLARES_PROPERTY → ArenaType.Vector2.length (Runtime property descriptor)
- ArenaType.Vector2 — DECLARES_PROPERTY → ArenaType.Vector2.lengthSquared (Runtime property descriptor)
- ArenaType.Vector2 — DECLARES_PROPERTY → ArenaType.Vector2.x (Runtime property descriptor)
- ArenaType.Vector2 — DECLARES_PROPERTY → ArenaType.Vector2.y (Runtime property descriptor)
- ArenaType.Vector2 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- ArenaType.WGPickleSerializer — DECLARES_METHOD → ArenaType.WGPickleSerializer.deserialize (Runtime class dictionary)
- ArenaType.WGPickleSerializer — DECLARES_METHOD → ArenaType.WGPickleSerializer.rollbackSideEffects (Runtime class dictionary)
- ArenaType.WGPickleSerializer — DECLARES_METHOD → ArenaType.WGPickleSerializer.serialize (Runtime class dictionary)
- ArenaType.WGPickleSerializer — INHERITS → persistent_data_cache_common.serializers.ISerializer (Runtime class __bases__)
- ArenaType._BonusTypeOverridesMixin — DECLARES_METHOD → ArenaType._BonusTypeOverridesMixin.setBonusTypeCfg (Runtime class dictionary)
- ArenaType._BonusTypeOverridesMixin — DECLARES_METHOD → ArenaType._BonusTypeOverridesMixin.useBonusTypeOverrides (Runtime class dictionary)
- ArenaType._BonusTypeOverridesMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- ArenaType._CacheSerializer — DECLARES_METHOD → ArenaType._CacheSerializer.deserialize (Runtime class dictionary)
- ArenaType._CacheSerializer — DECLARES_METHOD → ArenaType._CacheSerializer.rollbackSideEffects (Runtime class dictionary)
- ArenaType._CacheSerializer — INHERITS → persistent_data_cache_common.serializers.WGPickleSerializer (Runtime class __bases__)
- ArenaType._DroneSettingHolder — DECLARES_METHOD → ArenaType._DroneSettingHolder.getDefault (Runtime class dictionary)
- ArenaType._DroneSettingHolder — DECLARES_METHOD → ArenaType._DroneSettingHolder.getSpecificItemsCount (Runtime class dictionary)
- ArenaType._DroneSettingHolder — DECLARES_METHOD → ArenaType._DroneSettingHolder.getValue (Runtime class dictionary)
- ArenaType._DroneSettingHolder — DECLARES_METHOD → ArenaType._DroneSettingHolder.setDefault (Runtime class dictionary)
- ArenaType._DroneSettingHolder — DECLARES_METHOD → ArenaType._DroneSettingHolder.setValue (Runtime class dictionary)
- ArenaType._DroneSettingHolder — INHERITS → __builtin__.object (Runtime class __bases__)
- ArenaType.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- ArenaType.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- ArenaType.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- ArenaType — IMPORTS → helpers.i18n (Runtime module namespace reference)
- ArenaType — IMPORTS → items._xml (Runtime module namespace reference)
- ArenaType — IMPORTS → os (Runtime module namespace reference)
- ArenaType — IMPORTS → persistent_data_cache_common (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:31Z | runtime_introspection | Read-only REPL inventory: 119 symbols and 89 relationships.
