# VehicleStickers runtime API

- Module: VehicleStickers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:51Z
- Symbols: 266
- Resources: 0

## Runtime symbols

### VehicleStickers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 80, 
  "attribute_names": [
    "BattleReplay", 
    "BigWorld", 
    "CGF", 
    "ClanStickerPack", 
    "ComponentStickers", 
    "CustomizationType", 
    "DEBUG_STICKER_TEXTURE", 
    "DamageFromShotDecoder", 
    "DamageSticker", 
    "DamageStickerData", 
    "DebugStickerPack", 
    "DecalType", 
    "DetachedTurretPartIndexes", 
    "DetachedTurretPartNames", 
    "EmblemStickerPack", 
    "FixedEmblemStickerPack", 
    "FixedInscriptionStickerPack", 
    "GUI_ITEM_TYPE", 
    "GenericComponents", 
    "GpuDecals", 
    "ILobbyContext", 
    "INVALID_EFFECT_INDEX", 
    "IS_EDITOR", 
    "InscriptionStickerPack", 
    "Insignia", 
    "InsigniaStickerPack", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "Math", 
    "ModelStickers", 
    "Outfit", 
    "PersonalNumStickerPack", 
    "SLOT_DEFAULT_ALLOWED_MODEL", 
    "SlotMarkerComponent", 
    "SlotTypes", 
    "StickerAttributes", 
    "StickerPack", 
    "TankNodeNames", 
    "TankPartIndexes", 
    "TankPartNames", 
    "VEHICLE_HIT_EFFECT", 
    "VehicleStickers", 
    "VehicleStickersSystem", 
    "_CounterParams", 
    "_INSIGNIA_LETTER", 
    "_PersonalNumberTexParams", 
    "_StickerSlotPair", 
    "_TextureParams", 
    "_getAccountRepository", 
    "_logger", 
    "absolute_import", 
    "cgf_network", 
    "chain", 
    "dependency", 
    "division", 
    "game_events", 
    "getEmissionParams", 
    "getItemByCompactDescr", 
    "imghdr", 
    "isUseDebugStickers", 
    "items", 
    "logging", 
    "math", 
    "math_utils", 
    "namedtuple", 
    "resizeSegment", 
    "resolveDamageStickerPrefab", 
    "resolvePrefabStickerID", 
    "stricted_loading", 
    "typing", 
    "vehicle_composition", 
    "viewvalues", 
    "weakref", 
    "wrapped_options"
  ]
}

### VehicleStickers.ClanStickerPack

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_ALLOWED_PART_IDX", 
    "_ClanStickerPack__onClanEmblemLoaded", 
    "_NO_CLAN_ID", 
    "_isValidComponentIdx", 
    "_useTexture", 
    "attach", 
    "bind", 
    "lobbyContext", 
    "setClanId"
  ], 
  "bases": [
    "VehicleStickers.StickerPack"
  ]
}

### VehicleStickers.ClanStickerPack._ClanStickerPack__onClanEmblemLoaded

- Kind: method
- Signature: (self, _, data, componentIdx, stickerModel, isDamaged)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.ClanStickerPack"
}

### VehicleStickers.ClanStickerPack._isValidComponentIdx

- Kind: method
- Signature: (self, componentIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.ClanStickerPack"
}

### VehicleStickers.ClanStickerPack._useTexture

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.ClanStickerPack"
}

### VehicleStickers.ClanStickerPack.attach

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.ClanStickerPack"
}

### VehicleStickers.ClanStickerPack.bind

- Kind: method
- Signature: (self, componentIdx, componentSlot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.ClanStickerPack"
}

### VehicleStickers.ClanStickerPack.setClanId

- Kind: method
- Signature: (self, clanId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.ClanStickerPack"
}

### VehicleStickers.ComponentStickers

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

### VehicleStickers.CustomizationType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "APPLIED_TO_TYPES", 
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "COMMON_TYPES", 
    "DECAL", 
    "DISMOUNT_TYPE", 
    "FONT", 
    "FULL_RANGE", 
    "INSIGNIA", 
    "ITEM_GROUP", 
    "MODIFICATION", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RANGE", 
    "SEQUENCE", 
    "SIMPLE_OUTFIT_COMPONENT_TYPES", 
    "SIMPLE_TYPES", 
    "STAT_TRACKER", 
    "STYLE", 
    "STYLE_ONLY_RANGE", 
    "TYPES_FOR_EDITABLE_STYLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VehicleStickers.DEBUG_STICKER_TEXTURE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### VehicleStickers.DamageFromShotDecoder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ShotPoint", 
    "_ENCODED_SEGMENT_BITS", 
    "_PRIMARY_COLLISION_INDEX", 
    "collideHitPoint", 
    "convertComponentIndex", 
    "convertDynCollisionToParentCtx", 
    "encodeHitPoint", 
    "getNetworkIDFromEncodedHitPoint", 
    "getPartIndexByNetworkID", 
    "getPartName", 
    "hasDamaged", 
    "parseDamageStickerHitPoint", 
    "parseHitPoint", 
    "parseHitPoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VehicleStickers.DamageFromShotDecoder.collideHitPoint

- Kind: method
- Signature: (cls, compIdx, startPoint, endPoint, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.DamageFromShotDecoder"
}

### VehicleStickers.DamageFromShotDecoder.convertComponentIndex

- Kind: method
- Signature: (compIdx, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.DamageFromShotDecoder"
}

### VehicleStickers.DamageFromShotDecoder.convertDynCollisionToParentCtx

- Kind: method
- Signature: (cls, collisionRes, compIdx, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.DamageFromShotDecoder"
}

### VehicleStickers.DamageFromShotDecoder.encodeHitPoint

- Kind: method
- Signature: (cls, hitPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.DamageFromShotDecoder"
}

### VehicleStickers.DamageFromShotDecoder.getNetworkIDFromEncodedHitPoint

- Kind: method
- Signature: (cls, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.DamageFromShotDecoder"
}

### VehicleStickers.DamageFromShotDecoder.getPartIndexByNetworkID

- Kind: method
- Signature: (cls, spaceID, networkID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.DamageFromShotDecoder"
}

### VehicleStickers.DamageFromShotDecoder.getPartName

- Kind: method
- Signature: (partIndex, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.DamageFromShotDecoder"
}

### VehicleStickers.DamageFromShotDecoder.hasDamaged

- Kind: method
- Signature: (vehicleHitEffectCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.DamageFromShotDecoder"
}

### VehicleStickers.DamageFromShotDecoder.parseDamageStickerHitPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.DamageFromShotDecoder"
}

### VehicleStickers.DamageFromShotDecoder.parseHitPoint

- Kind: method
- Signature: (cls, hitPoint, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.DamageFromShotDecoder"
}

### VehicleStickers.DamageFromShotDecoder.parseHitPoints

- Kind: method
- Signature: (cls, hitPoints, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.DamageFromShotDecoder"
}

### VehicleStickers.DamageSticker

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

### VehicleStickers.DamageStickerData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

DamageStickerData(componentIdx, segStart, segEnd, caliber, hitType, shellType)

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "caliber", 
    "componentIdx", 
    "hitType", 
    "segEnd", 
    "segStart", 
    "shellType"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### VehicleStickers.DamageStickerData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.DamageStickerData"
}

### VehicleStickers.DamageStickerData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new DamageStickerData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "VehicleStickers.DamageStickerData"
}

### VehicleStickers.DamageStickerData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new DamageStickerData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "VehicleStickers.DamageStickerData"
}

### VehicleStickers.DamageStickerData.caliber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers.DamageStickerData"
}

### VehicleStickers.DamageStickerData.componentIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers.DamageStickerData"
}

### VehicleStickers.DamageStickerData.hitType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers.DamageStickerData"
}

### VehicleStickers.DamageStickerData.segEnd

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers.DamageStickerData"
}

### VehicleStickers.DamageStickerData.segStart

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers.DamageStickerData"
}

### VehicleStickers.DamageStickerData.shellType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers.DamageStickerData"
}

### VehicleStickers.DebugStickerPack

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_ALLOWED_PART_IDX", 
    "_getStickerAttributes", 
    "_getStickerSize", 
    "bind", 
    "setClanId", 
    "setInsigniaRank"
  ], 
  "bases": [
    "VehicleStickers.StickerPack"
  ]
}

### VehicleStickers.DebugStickerPack._getStickerAttributes

- Kind: method
- Signature: (self, slot, sticker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.DebugStickerPack"
}

### VehicleStickers.DebugStickerPack._getStickerSize

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.DebugStickerPack"
}

### VehicleStickers.DebugStickerPack.bind

- Kind: method
- Signature: (self, componentIdx, componentSlot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.DebugStickerPack"
}

### VehicleStickers.DebugStickerPack.setClanId

- Kind: method
- Signature: (self, clanId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.DebugStickerPack"
}

### VehicleStickers.DebugStickerPack.setInsigniaRank

- Kind: method
- Signature: (self, insigniaRank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.DebugStickerPack"
}

### VehicleStickers.DecalType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "EMBLEM", 
    "INSCRIPTION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VehicleStickers.DetachedTurretPartIndexes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "GUN", 
    "TURRET", 
    "getName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VehicleStickers.DetachedTurretPartIndexes.getName

- Kind: method
- Signature: (idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.DetachedTurretPartIndexes"
}

### VehicleStickers.DetachedTurretPartNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "getIdx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VehicleStickers.DetachedTurretPartNames.getIdx

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.DetachedTurretPartNames"
}

### VehicleStickers.EmblemStickerPack

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_ALLOWED_PART_IDX", 
    "_EmblemStickerPack__convertToParams", 
    "bind"
  ], 
  "bases": [
    "VehicleStickers.StickerPack"
  ]
}

### VehicleStickers.EmblemStickerPack._EmblemStickerPack__convertToParams

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.EmblemStickerPack"
}

### VehicleStickers.EmblemStickerPack.bind

- Kind: method
- Signature: (self, componentIdx, componentSlot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.EmblemStickerPack"
}

### VehicleStickers.FixedEmblemStickerPack

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_ALLOWED_PART_IDX", 
    "_getDefaultParams", 
    "bind"
  ], 
  "bases": [
    "VehicleStickers.StickerPack"
  ]
}

### VehicleStickers.FixedEmblemStickerPack._getDefaultParams

- Kind: method
- Signature: (self, stickerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.FixedEmblemStickerPack"
}

### VehicleStickers.FixedEmblemStickerPack.bind

- Kind: method
- Signature: (self, componentIdx, componentSlot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.FixedEmblemStickerPack"
}

### VehicleStickers.FixedInscriptionStickerPack

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_ALLOWED_PART_IDX", 
    "_getStickerAttributes", 
    "_getStickerSize"
  ], 
  "bases": [
    "VehicleStickers.FixedEmblemStickerPack"
  ]
}

### VehicleStickers.FixedInscriptionStickerPack._getStickerAttributes

- Kind: method
- Signature: (self, slot, sticker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.FixedInscriptionStickerPack"
}

### VehicleStickers.FixedInscriptionStickerPack._getStickerSize

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.FixedInscriptionStickerPack"
}

### VehicleStickers.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### VehicleStickers.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VehicleStickers.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.ILobbyContext"
}

### VehicleStickers.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.ILobbyContext"
}

### VehicleStickers.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.ILobbyContext"
}

### VehicleStickers.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.ILobbyContext"
}

### VehicleStickers.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers.ILobbyContext"
}

### VehicleStickers.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.ILobbyContext"
}

### VehicleStickers.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.ILobbyContext"
}

### VehicleStickers.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.ILobbyContext"
}

### VehicleStickers.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.ILobbyContext"
}

### VehicleStickers.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.ILobbyContext"
}

### VehicleStickers.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.ILobbyContext"
}

### VehicleStickers.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.ILobbyContext"
}

### VehicleStickers.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.ILobbyContext"
}

### VehicleStickers.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.ILobbyContext"
}

### VehicleStickers.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.ILobbyContext"
}

### VehicleStickers.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.ILobbyContext"
}

### VehicleStickers.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.ILobbyContext"
}

### VehicleStickers.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.ILobbyContext"
}

### VehicleStickers.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.ILobbyContext"
}

### VehicleStickers.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.ILobbyContext"
}

### VehicleStickers.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.ILobbyContext"
}

### VehicleStickers.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.ILobbyContext"
}

### VehicleStickers.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.ILobbyContext"
}

### VehicleStickers.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.ILobbyContext"
}

### VehicleStickers.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers.ILobbyContext"
}

### VehicleStickers.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.ILobbyContext"
}

### VehicleStickers.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.ILobbyContext"
}

### VehicleStickers.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.ILobbyContext"
}

### VehicleStickers.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.ILobbyContext"
}

### VehicleStickers.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.ILobbyContext"
}

### VehicleStickers.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.ILobbyContext"
}

### VehicleStickers.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.ILobbyContext"
}

### VehicleStickers.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.ILobbyContext"
}

### VehicleStickers.INVALID_EFFECT_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### VehicleStickers.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### VehicleStickers.InscriptionStickerPack

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_ALLOWED_PART_IDX", 
    "_convertToParams", 
    "_getStickerAttributes", 
    "_getStickerSize", 
    "bind"
  ], 
  "bases": [
    "VehicleStickers.StickerPack"
  ]
}

### VehicleStickers.InscriptionStickerPack._convertToParams

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.InscriptionStickerPack"
}

### VehicleStickers.InscriptionStickerPack._getStickerAttributes

- Kind: method
- Signature: (self, slot, sticker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.InscriptionStickerPack"
}

### VehicleStickers.InscriptionStickerPack._getStickerSize

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.InscriptionStickerPack"
}

### VehicleStickers.InscriptionStickerPack.bind

- Kind: method
- Signature: (self, componentIdx, componentSlot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.InscriptionStickerPack"
}

### VehicleStickers.Insignia

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "Indexes", 
    "NodeNames", 
    "Types"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VehicleStickers.InsigniaStickerPack

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_ALLOWED_PART_IDX", 
    "_NO_INSIGNIA_RANK", 
    "_convertToCounter", 
    "_convertToInsignia", 
    "_getDefaultParams", 
    "_getStickerAttributes", 
    "_isValidComponentIdx", 
    "attach", 
    "bind", 
    "setInsigniaRank", 
    "update"
  ], 
  "bases": [
    "VehicleStickers.StickerPack"
  ]
}

### VehicleStickers.InsigniaStickerPack._convertToCounter

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.InsigniaStickerPack"
}

### VehicleStickers.InsigniaStickerPack._convertToInsignia

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.InsigniaStickerPack"
}

### VehicleStickers.InsigniaStickerPack._getDefaultParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.InsigniaStickerPack"
}

### VehicleStickers.InsigniaStickerPack._getStickerAttributes

- Kind: method
- Signature: (self, slot, sticker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.InsigniaStickerPack"
}

### VehicleStickers.InsigniaStickerPack._isValidComponentIdx

- Kind: method
- Signature: (self, componentIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.InsigniaStickerPack"
}

### VehicleStickers.InsigniaStickerPack.attach

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.InsigniaStickerPack"
}

### VehicleStickers.InsigniaStickerPack.bind

- Kind: method
- Signature: (self, componentIdx, componentSlot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.InsigniaStickerPack"
}

### VehicleStickers.InsigniaStickerPack.setInsigniaRank

- Kind: method
- Signature: (self, insigniaRank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.InsigniaStickerPack"
}

### VehicleStickers.InsigniaStickerPack.update

- Kind: method
- Signature: (self, componentIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.InsigniaStickerPack"
}

### VehicleStickers.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### VehicleStickers.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### VehicleStickers.ModelStickers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "addDamageSticker", 
    "attachInsigniaSticker", 
    "attachStickers", 
    "bindReceiver", 
    "delDamageSticker", 
    "detachStickers", 
    "partIdx", 
    "partIdxOverriden", 
    "setAlpha", 
    "unbindReceiver", 
    "updateClanSticker", 
    "updateInsigniaSticker"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VehicleStickers.ModelStickers.addDamageSticker

- Kind: method
- Signature: (self, stickerID, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.ModelStickers"
}

### VehicleStickers.ModelStickers.attachInsigniaSticker

- Kind: method
- Signature: (self, modelLink, partIdx, offsetToRootMatrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.ModelStickers"
}

### VehicleStickers.ModelStickers.attachStickers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.ModelStickers"
}

### VehicleStickers.ModelStickers.bindReceiver

- Kind: method
- Signature: (self, receiverId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.ModelStickers"
}

### VehicleStickers.ModelStickers.delDamageSticker

- Kind: method
- Signature: (self, handle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.ModelStickers"
}

### VehicleStickers.ModelStickers.detachStickers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.ModelStickers"
}

### VehicleStickers.ModelStickers.partIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers.ModelStickers"
}

### VehicleStickers.ModelStickers.partIdxOverriden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers.ModelStickers"
}

### VehicleStickers.ModelStickers.setAlpha

- Kind: method
- Signature: (self, stickersAlpha)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.ModelStickers"
}

### VehicleStickers.ModelStickers.unbindReceiver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.ModelStickers"
}

### VehicleStickers.ModelStickers.updateClanSticker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.ModelStickers"
}

### VehicleStickers.ModelStickers.updateInsigniaSticker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.ModelStickers"
}

### VehicleStickers.Outfit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 54, 
  "attribute_names": [
    "_Outfit__getTypeRegions", 
    "_Outfit__itemsCounter", 
    "_Outfit__styleProgressionLevel", 
    "_Outfit__styleSerialNumber", 
    "_construct", 
    "_containers", 
    "_id", 
    "_originalCDT", 
    "_styleDescr", 
    "_validateVehicle", 
    "_vehicleCD", 
    "adjust", 
    "chassis", 
    "clear", 
    "containers", 
    "copy", 
    "customizationDisplayType", 
    "diff", 
    "discard", 
    "getContainer", 
    "gun", 
    "has", 
    "hull", 
    "id", 
    "invalidate", 
    "invalidateItemsCounter", 
    "isEmpty", 
    "isEqual", 
    "items", 
    "itemsCounter", 
    "itemsFull", 
    "misc", 
    "modelsSet", 
    "originalCustomizationDisplayType", 
    "pack", 
    "patch", 
    "progressionLevel", 
    "removePreview", 
    "removeStyle", 
    "serialNumber", 
    "setContainer", 
    "setProgressionLevel", 
    "setSerialNumber", 
    "slots", 
    "slotsData", 
    "style", 
    "turret", 
    "vehicleCD"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.HasStrCD"
  ]
}

### VehicleStickers.Outfit._Outfit__getTypeRegions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.Outfit"
}

### VehicleStickers.Outfit._construct

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.Outfit"
}

### VehicleStickers.Outfit._validateVehicle

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.Outfit"
}

### VehicleStickers.Outfit.adjust

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.Outfit"
}

### VehicleStickers.Outfit.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers.Outfit"
}

### VehicleStickers.Outfit.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.Outfit"
}

### VehicleStickers.Outfit.containers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.Outfit"
}

### VehicleStickers.Outfit.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.Outfit"
}

### VehicleStickers.Outfit.customizationDisplayType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.Outfit"
}

### VehicleStickers.Outfit.diff

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.Outfit"
}

### VehicleStickers.Outfit.discard

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.Outfit"
}

### VehicleStickers.Outfit.getContainer

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.Outfit"
}

### VehicleStickers.Outfit.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers.Outfit"
}

### VehicleStickers.Outfit.has

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.Outfit"
}

### VehicleStickers.Outfit.hull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers.Outfit"
}

### VehicleStickers.Outfit.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers.Outfit"
}

### VehicleStickers.Outfit.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.Outfit"
}

### VehicleStickers.Outfit.invalidateItemsCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.Outfit"
}

### VehicleStickers.Outfit.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.Outfit"
}

### VehicleStickers.Outfit.isEqual

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.Outfit"
}

### VehicleStickers.Outfit.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.Outfit"
}

### VehicleStickers.Outfit.itemsCounter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers.Outfit"
}

### VehicleStickers.Outfit.itemsFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.Outfit"
}

### VehicleStickers.Outfit.misc

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers.Outfit"
}

### VehicleStickers.Outfit.modelsSet

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers.Outfit"
}

### VehicleStickers.Outfit.originalCustomizationDisplayType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers.Outfit"
}

### VehicleStickers.Outfit.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.Outfit"
}

### VehicleStickers.Outfit.patch

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.Outfit"
}

### VehicleStickers.Outfit.progressionLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers.Outfit"
}

### VehicleStickers.Outfit.removePreview

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.Outfit"
}

### VehicleStickers.Outfit.removeStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.Outfit"
}

### VehicleStickers.Outfit.serialNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers.Outfit"
}

### VehicleStickers.Outfit.setContainer

- Kind: method
- Signature: (self, areaID, container)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.Outfit"
}

### VehicleStickers.Outfit.setProgressionLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.Outfit"
}

### VehicleStickers.Outfit.setSerialNumber

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.Outfit"
}

### VehicleStickers.Outfit.slots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.Outfit"
}

### VehicleStickers.Outfit.slotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.Outfit"
}

### VehicleStickers.Outfit.style

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers.Outfit"
}

### VehicleStickers.Outfit.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers.Outfit"
}

### VehicleStickers.Outfit.vehicleCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers.Outfit"
}

### VehicleStickers.PersonalNumStickerPack

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_ALLOWED_PART_IDX", 
    "_convertToParams", 
    "_getStickerSize", 
    "attach", 
    "bind"
  ], 
  "bases": [
    "VehicleStickers.StickerPack"
  ]
}

### VehicleStickers.PersonalNumStickerPack._convertToParams

- Kind: method
- Signature: (self, item, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.PersonalNumStickerPack"
}

### VehicleStickers.PersonalNumStickerPack._getStickerSize

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.PersonalNumStickerPack"
}

### VehicleStickers.PersonalNumStickerPack.attach

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.PersonalNumStickerPack"
}

### VehicleStickers.PersonalNumStickerPack.bind

- Kind: method
- Signature: (self, componentIdx, componentSlot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.PersonalNumStickerPack"
}

### VehicleStickers.SLOT_DEFAULT_ALLOWED_MODEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### VehicleStickers.SlotMarkerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "slotName"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### VehicleStickers.SlotMarkerComponent.slotName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers.SlotMarkerComponent"
}

### VehicleStickers.SlotTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "CLAN", 
    "FIXED_EMBLEM", 
    "FIXED_INSCRIPTION", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "INSIGNIA_ON_GUN", 
    "PLAYER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VehicleStickers.StickerAttributes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "APPLY_TO_FABRIC", 
    "DOUBLESIDED", 
    "IS_INSCRIPTION", 
    "IS_MIRRORED", 
    "IS_UV_PROPORTIONAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VehicleStickers.StickerPack

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_ALLOWED_PART_IDX", 
    "_getStickerAttributes", 
    "_getStickerSize", 
    "_isValidComponentIdx", 
    "_useTexture", 
    "attach", 
    "bind", 
    "detach", 
    "getData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VehicleStickers.StickerPack._getStickerAttributes

- Kind: method
- Signature: (self, slot, sticker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.StickerPack"
}

### VehicleStickers.StickerPack._getStickerSize

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.StickerPack"
}

### VehicleStickers.StickerPack._isValidComponentIdx

- Kind: method
- Signature: (self, componentIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.StickerPack"
}

### VehicleStickers.StickerPack._useTexture

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.StickerPack"
}

### VehicleStickers.StickerPack.attach

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.StickerPack"
}

### VehicleStickers.StickerPack.bind

- Kind: method
- Signature: (self, componentIdx, componentSlot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.StickerPack"
}

### VehicleStickers.StickerPack.detach

- Kind: method
- Signature: (self, componentIdx, stickerModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.StickerPack"
}

### VehicleStickers.StickerPack.getData

- Kind: method
- Signature: (self, componentIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.StickerPack"
}

### VehicleStickers.TankNodeNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "CHASSIS_MID_TRAIL", 
    "GUI", 
    "GUN_FIRE", 
    "GUN_INCLINATION", 
    "GUN_JOINT", 
    "GUN_RECOIL", 
    "GUN_RECOIL_L", 
    "GUN_RECOIL_R", 
    "HULL_FIRE_1", 
    "HULL_SWINGING", 
    "TRACK_LEFT_FRONT", 
    "TRACK_LEFT_MID", 
    "TRACK_LEFT_REAR", 
    "TRACK_LEFT_UP_FRONT", 
    "TRACK_LEFT_UP_REAR", 
    "TRACK_RIGHT_FRONT", 
    "TRACK_RIGHT_MID", 
    "TRACK_RIGHT_REAR", 
    "TRACK_RIGHT_UP_FRONT", 
    "TRACK_RIGHT_UP_REAR", 
    "TURRET_JOINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VehicleStickers.TankPartIndexes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VehicleStickers.TankPartIndexes.getName

- Kind: method
- Signature: (idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.TankPartIndexes"
}

### VehicleStickers.TankPartNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getActualNodeNameByPartName", 
    "getIdx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VehicleStickers.TankPartNames.getActualNodeNameByPartName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.TankPartNames"
}

### VehicleStickers.TankPartNames.getIdx

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.TankPartNames"
}

### VehicleStickers.VEHICLE_HIT_EFFECT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "ARMOR_NOT_PIERCED", 
    "ARMOR_PIERCED", 
    "ARMOR_PIERCED_DEVICE_DAMAGED", 
    "ARMOR_PIERCED_NO_DAMAGE", 
    "CRITICAL_HIT", 
    "FINAL_RICOCHET", 
    "INTERMEDIATE_RICOCHET", 
    "INVALID", 
    "MAX_CODE", 
    "PIERCED_DAMAGED_HITS", 
    "PIERCED_HITS", 
    "RICOCHETS", 
    "_GROUP_MAPPING", 
    "getEffectGroup"
  ], 
  "bases": []
}

### VehicleStickers.VEHICLE_HIT_EFFECT.getEffectGroup

- Kind: method
- Signature: (cls, hitEffect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.VEHICLE_HIT_EFFECT"
}

### VehicleStickers.VehicleStickers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "_VehicleStickers__addChildPartDamageSticker", 
    "_VehicleStickers__addDamageStickerGO", 
    "_VehicleStickers__addParametrizedDamageSticker", 
    "_VehicleStickers__delParametrizedDamageSticker", 
    "_VehicleStickers__getDamageStickerGoByNetworkId", 
    "_VehicleStickers__getInsigniaAttachNode", 
    "_VehicleStickers__getSlotGoByComponentIdx", 
    "_VehicleStickers__setAlpha", 
    "_VehicleStickers__setShow", 
    "_createComponentSlots", 
    "_createDebugStickerPacks", 
    "_createGunSlots", 
    "_createStickerPacks", 
    "_filterClanEmblems", 
    "_hasModelsSetClanSlots", 
    "_mtvm_original_createStickerPacks", 
    "addDamageSticker", 
    "alpha", 
    "attach", 
    "attachInsigniaReceiverStickers", 
    "bindReceiver", 
    "delDamageSticker", 
    "detach", 
    "getCurrentInsigniaRank", 
    "getStickerPack", 
    "processPendingDamageStickers", 
    "setClanID", 
    "setInsigniaRank", 
    "show", 
    "unbindReceiver"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VehicleStickers.VehicleStickers._VehicleStickers__addChildPartDamageSticker

- Kind: method
- Signature: (self, code, stickerID, data, spaceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.VehicleStickers"
}

### VehicleStickers.VehicleStickers._VehicleStickers__addDamageStickerGO

- Kind: method
- Signature: (code, stickerID, data, spaceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.VehicleStickers"
}

### VehicleStickers.VehicleStickers._VehicleStickers__addParametrizedDamageSticker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.VehicleStickers"
}

### VehicleStickers.VehicleStickers._VehicleStickers__delParametrizedDamageSticker

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.VehicleStickers"
}

### VehicleStickers.VehicleStickers._VehicleStickers__getDamageStickerGoByNetworkId

- Kind: method
- Signature: (code, spaceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.VehicleStickers"
}

### VehicleStickers.VehicleStickers._VehicleStickers__getInsigniaAttachNode

- Kind: method
- Signature: (self, insigniaType, isDamaged, compoundModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.VehicleStickers"
}

### VehicleStickers.VehicleStickers._VehicleStickers__getSlotGoByComponentIdx

- Kind: method
- Signature: (self, componentIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.VehicleStickers"
}

### VehicleStickers.VehicleStickers._VehicleStickers__setAlpha

- Kind: method
- Signature: (self, alpha)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.VehicleStickers"
}

### VehicleStickers.VehicleStickers._VehicleStickers__setShow

- Kind: method
- Signature: (self, show)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.VehicleStickers"
}

### VehicleStickers.VehicleStickers._createComponentSlots

- Kind: method
- Signature: (cls, vehicleDesc, showEmblemsOnGun, modelsSet)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.VehicleStickers"
}

### VehicleStickers.VehicleStickers._createDebugStickerPacks

- Kind: method
- Signature: (self, vehicleDesc, outfit, insigniaRank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.VehicleStickers"
}

### VehicleStickers.VehicleStickers._createGunSlots

- Kind: method
- Signature: (cls, vehicleDesc, modelsSet)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.VehicleStickers"
}

### VehicleStickers.VehicleStickers._createStickerPacks

- Kind: method
- Signature: (self, vehicleDesc, outfit, insigniaRank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.VehicleStickers"
}

### VehicleStickers.VehicleStickers._filterClanEmblems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.VehicleStickers"
}

### VehicleStickers.VehicleStickers._hasModelsSetClanSlots

- Kind: method
- Signature: (cls, vehicleDesc, modelsSet)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.VehicleStickers"
}

### VehicleStickers.VehicleStickers._mtvm_original_createStickerPacks

- Kind: method
- Signature: (self, vehicleDesc, outfit, insigniaRank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.VehicleStickers"
}

### VehicleStickers.VehicleStickers.addDamageSticker

- Kind: method
- Signature: (self, code, stickerID, prefabEffIndex, data, collisionComponent, isCompositionReady, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.VehicleStickers"
}

### VehicleStickers.VehicleStickers.alpha

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "VehicleStickers.VehicleStickers"
}

### VehicleStickers.VehicleStickers.attach

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.VehicleStickers"
}

### VehicleStickers.VehicleStickers.attachInsigniaReceiverStickers

- Kind: method
- Signature: (self, vehiclePart, modelLink, offsetToRootMatrix, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.VehicleStickers"
}

### VehicleStickers.VehicleStickers.bindReceiver

- Kind: method
- Signature: (self, partIdx, receiverId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.VehicleStickers"
}

### VehicleStickers.VehicleStickers.delDamageSticker

- Kind: method
- Signature: (self, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.VehicleStickers"
}

### VehicleStickers.VehicleStickers.detach

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.VehicleStickers"
}

### VehicleStickers.VehicleStickers.getCurrentInsigniaRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.VehicleStickers"
}

### VehicleStickers.VehicleStickers.getStickerPack

- Kind: method
- Signature: (self, packType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.VehicleStickers"
}

### VehicleStickers.VehicleStickers.processPendingDamageStickers

- Kind: method
- Signature: (self, collisionComponent, isCompositionReady)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.VehicleStickers"
}

### VehicleStickers.VehicleStickers.setClanID

- Kind: method
- Signature: (self, clanID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.VehicleStickers"
}

### VehicleStickers.VehicleStickers.setInsigniaRank

- Kind: method
- Signature: (self, insigniaRank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.VehicleStickers"
}

### VehicleStickers.VehicleStickers.show

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "VehicleStickers.VehicleStickers"
}

### VehicleStickers.VehicleStickers.unbindReceiver

- Kind: method
- Signature: (self, partIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.VehicleStickers"
}

### VehicleStickers.VehicleStickersSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "Reactions", 
    "ReceiverAccess", 
    "StickerActivated", 
    "StickerDeactivated", 
    "getReceiverId", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### VehicleStickers.VehicleStickersSystem.getReceiverId

- Kind: method
- Signature: (self, gameObject, partIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.VehicleStickersSystem"
}

### VehicleStickers.VehicleStickersSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers.VehicleStickersSystem"
}

### VehicleStickers._CounterParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

CounterParams(atlas, alphabet, mirror)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "alphabet", 
    "atlas", 
    "mirror"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### VehicleStickers._CounterParams._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers._CounterParams"
}

### VehicleStickers._CounterParams._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CounterParams object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "VehicleStickers._CounterParams"
}

### VehicleStickers._CounterParams._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CounterParams object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "VehicleStickers._CounterParams"
}

### VehicleStickers._CounterParams.alphabet

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers._CounterParams"
}

### VehicleStickers._CounterParams.atlas

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers._CounterParams"
}

### VehicleStickers._CounterParams.mirror

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers._CounterParams"
}

### VehicleStickers._INSIGNIA_LETTER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### VehicleStickers._PersonalNumberTexParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

PersonalNumberTexParams(textureName, textureMap, text, fontMask, digitsCount)

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "digitsCount", 
    "fontMask", 
    "text", 
    "textureMap", 
    "textureName"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### VehicleStickers._PersonalNumberTexParams._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers._PersonalNumberTexParams"
}

### VehicleStickers._PersonalNumberTexParams._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new PersonalNumberTexParams object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "VehicleStickers._PersonalNumberTexParams"
}

### VehicleStickers._PersonalNumberTexParams._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new PersonalNumberTexParams object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "VehicleStickers._PersonalNumberTexParams"
}

### VehicleStickers._PersonalNumberTexParams.digitsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers._PersonalNumberTexParams"
}

### VehicleStickers._PersonalNumberTexParams.fontMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers._PersonalNumberTexParams"
}

### VehicleStickers._PersonalNumberTexParams.text

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers._PersonalNumberTexParams"
}

### VehicleStickers._PersonalNumberTexParams.textureMap

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers._PersonalNumberTexParams"
}

### VehicleStickers._PersonalNumberTexParams.textureName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers._PersonalNumberTexParams"
}

### VehicleStickers._StickerSlotPair

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_StickerSlotPair(componentSlot, stickerParams, emissionParams)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "componentSlot", 
    "emissionParams", 
    "stickerParams"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### VehicleStickers._StickerSlotPair._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers._StickerSlotPair"
}

### VehicleStickers._StickerSlotPair._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _StickerSlotPair object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "VehicleStickers._StickerSlotPair"
}

### VehicleStickers._StickerSlotPair._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _StickerSlotPair object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "VehicleStickers._StickerSlotPair"
}

### VehicleStickers._StickerSlotPair.componentSlot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers._StickerSlotPair"
}

### VehicleStickers._StickerSlotPair.emissionParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers._StickerSlotPair"
}

### VehicleStickers._StickerSlotPair.stickerParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers._StickerSlotPair"
}

### VehicleStickers._TextureParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TextureParams(textureName, bumpTextureName, mirror)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "bumpTextureName", 
    "mirror", 
    "textureName"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### VehicleStickers._TextureParams._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleStickers._TextureParams"
}

### VehicleStickers._TextureParams._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TextureParams object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "VehicleStickers._TextureParams"
}

### VehicleStickers._TextureParams._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TextureParams object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "VehicleStickers._TextureParams"
}

### VehicleStickers._TextureParams.bumpTextureName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers._TextureParams"
}

### VehicleStickers._TextureParams.mirror

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers._TextureParams"
}

### VehicleStickers._TextureParams.textureName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleStickers._TextureParams"
}

### VehicleStickers._getAccountRepository

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### VehicleStickers._logger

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

### VehicleStickers.chain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VehicleStickers.getEmissionParams

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### VehicleStickers.getItemByCompactDescr

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### VehicleStickers.isUseDebugStickers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### VehicleStickers.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### VehicleStickers.resizeSegment

- Kind: function
- Signature: (segStart, segEnd, segLength)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### VehicleStickers.resolveDamageStickerPrefab

- Kind: function
- Signature: (prefabEffIndex, hitType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### VehicleStickers.resolvePrefabStickerID

- Kind: function
- Signature: (prefabEffIndex, hitType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### VehicleStickers.viewvalues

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

- VehicleStickers.ClanStickerPack — DECLARES_METHOD → VehicleStickers.ClanStickerPack._ClanStickerPack__onClanEmblemLoaded (Runtime class dictionary)
- VehicleStickers.ClanStickerPack — DECLARES_METHOD → VehicleStickers.ClanStickerPack._isValidComponentIdx (Runtime class dictionary)
- VehicleStickers.ClanStickerPack — DECLARES_METHOD → VehicleStickers.ClanStickerPack._useTexture (Runtime class dictionary)
- VehicleStickers.ClanStickerPack — DECLARES_METHOD → VehicleStickers.ClanStickerPack.attach (Runtime class dictionary)
- VehicleStickers.ClanStickerPack — DECLARES_METHOD → VehicleStickers.ClanStickerPack.bind (Runtime class dictionary)
- VehicleStickers.ClanStickerPack — DECLARES_METHOD → VehicleStickers.ClanStickerPack.setClanId (Runtime class dictionary)
- VehicleStickers.ClanStickerPack — INHERITS → VehicleStickers.StickerPack (Runtime class __bases__)
- VehicleStickers.ComponentStickers — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleStickers.CustomizationType — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleStickers.DamageFromShotDecoder — DECLARES_METHOD → VehicleStickers.DamageFromShotDecoder.collideHitPoint (Runtime class dictionary)
- VehicleStickers.DamageFromShotDecoder — DECLARES_METHOD → VehicleStickers.DamageFromShotDecoder.convertComponentIndex (Runtime class dictionary)
- VehicleStickers.DamageFromShotDecoder — DECLARES_METHOD → VehicleStickers.DamageFromShotDecoder.convertDynCollisionToParentCtx (Runtime class dictionary)
- VehicleStickers.DamageFromShotDecoder — DECLARES_METHOD → VehicleStickers.DamageFromShotDecoder.encodeHitPoint (Runtime class dictionary)
- VehicleStickers.DamageFromShotDecoder — DECLARES_METHOD → VehicleStickers.DamageFromShotDecoder.getNetworkIDFromEncodedHitPoint (Runtime class dictionary)
- VehicleStickers.DamageFromShotDecoder — DECLARES_METHOD → VehicleStickers.DamageFromShotDecoder.getPartIndexByNetworkID (Runtime class dictionary)
- VehicleStickers.DamageFromShotDecoder — DECLARES_METHOD → VehicleStickers.DamageFromShotDecoder.getPartName (Runtime class dictionary)
- VehicleStickers.DamageFromShotDecoder — DECLARES_METHOD → VehicleStickers.DamageFromShotDecoder.hasDamaged (Runtime class dictionary)
- VehicleStickers.DamageFromShotDecoder — DECLARES_METHOD → VehicleStickers.DamageFromShotDecoder.parseDamageStickerHitPoint (Runtime class dictionary)
- VehicleStickers.DamageFromShotDecoder — DECLARES_METHOD → VehicleStickers.DamageFromShotDecoder.parseHitPoint (Runtime class dictionary)
- VehicleStickers.DamageFromShotDecoder — DECLARES_METHOD → VehicleStickers.DamageFromShotDecoder.parseHitPoints (Runtime class dictionary)
- VehicleStickers.DamageFromShotDecoder — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleStickers.DamageStickerData — DECLARES_METHOD → VehicleStickers.DamageStickerData._asdict (Runtime class dictionary)
- VehicleStickers.DamageStickerData — DECLARES_METHOD → VehicleStickers.DamageStickerData._make (Runtime class dictionary)
- VehicleStickers.DamageStickerData — DECLARES_METHOD → VehicleStickers.DamageStickerData._replace (Runtime class dictionary)
- VehicleStickers.DamageStickerData — DECLARES_PROPERTY → VehicleStickers.DamageStickerData.caliber (Runtime property descriptor)
- VehicleStickers.DamageStickerData — DECLARES_PROPERTY → VehicleStickers.DamageStickerData.componentIdx (Runtime property descriptor)
- VehicleStickers.DamageStickerData — DECLARES_PROPERTY → VehicleStickers.DamageStickerData.hitType (Runtime property descriptor)
- VehicleStickers.DamageStickerData — DECLARES_PROPERTY → VehicleStickers.DamageStickerData.segEnd (Runtime property descriptor)
- VehicleStickers.DamageStickerData — DECLARES_PROPERTY → VehicleStickers.DamageStickerData.segStart (Runtime property descriptor)
- VehicleStickers.DamageStickerData — DECLARES_PROPERTY → VehicleStickers.DamageStickerData.shellType (Runtime property descriptor)
- VehicleStickers.DamageStickerData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- VehicleStickers.DamageSticker — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleStickers.DebugStickerPack — DECLARES_METHOD → VehicleStickers.DebugStickerPack._getStickerAttributes (Runtime class dictionary)
- VehicleStickers.DebugStickerPack — DECLARES_METHOD → VehicleStickers.DebugStickerPack._getStickerSize (Runtime class dictionary)
- VehicleStickers.DebugStickerPack — DECLARES_METHOD → VehicleStickers.DebugStickerPack.bind (Runtime class dictionary)
- VehicleStickers.DebugStickerPack — DECLARES_METHOD → VehicleStickers.DebugStickerPack.setClanId (Runtime class dictionary)
- VehicleStickers.DebugStickerPack — DECLARES_METHOD → VehicleStickers.DebugStickerPack.setInsigniaRank (Runtime class dictionary)
- VehicleStickers.DebugStickerPack — INHERITS → VehicleStickers.StickerPack (Runtime class __bases__)
- VehicleStickers.DecalType — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleStickers.DetachedTurretPartIndexes — DECLARES_METHOD → VehicleStickers.DetachedTurretPartIndexes.getName (Runtime class dictionary)
- VehicleStickers.DetachedTurretPartIndexes — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleStickers.DetachedTurretPartNames — DECLARES_METHOD → VehicleStickers.DetachedTurretPartNames.getIdx (Runtime class dictionary)
- VehicleStickers.DetachedTurretPartNames — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleStickers.EmblemStickerPack — DECLARES_METHOD → VehicleStickers.EmblemStickerPack._EmblemStickerPack__convertToParams (Runtime class dictionary)
- VehicleStickers.EmblemStickerPack — DECLARES_METHOD → VehicleStickers.EmblemStickerPack.bind (Runtime class dictionary)
- VehicleStickers.EmblemStickerPack — INHERITS → VehicleStickers.StickerPack (Runtime class __bases__)
- VehicleStickers.FixedEmblemStickerPack — DECLARES_METHOD → VehicleStickers.FixedEmblemStickerPack._getDefaultParams (Runtime class dictionary)
- VehicleStickers.FixedEmblemStickerPack — DECLARES_METHOD → VehicleStickers.FixedEmblemStickerPack.bind (Runtime class dictionary)
- VehicleStickers.FixedEmblemStickerPack — INHERITS → VehicleStickers.StickerPack (Runtime class __bases__)
- VehicleStickers.FixedInscriptionStickerPack — DECLARES_METHOD → VehicleStickers.FixedInscriptionStickerPack._getStickerAttributes (Runtime class dictionary)
- VehicleStickers.FixedInscriptionStickerPack — DECLARES_METHOD → VehicleStickers.FixedInscriptionStickerPack._getStickerSize (Runtime class dictionary)
- VehicleStickers.FixedInscriptionStickerPack — INHERITS → VehicleStickers.FixedEmblemStickerPack (Runtime class __bases__)
- VehicleStickers.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- VehicleStickers.ILobbyContext — DECLARES_METHOD → VehicleStickers.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- VehicleStickers.ILobbyContext — DECLARES_METHOD → VehicleStickers.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- VehicleStickers.ILobbyContext — DECLARES_METHOD → VehicleStickers.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- VehicleStickers.ILobbyContext — DECLARES_METHOD → VehicleStickers.ILobbyContext.clear (Runtime class dictionary)
- VehicleStickers.ILobbyContext — DECLARES_METHOD → VehicleStickers.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- VehicleStickers.ILobbyContext — DECLARES_METHOD → VehicleStickers.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- VehicleStickers.ILobbyContext — DECLARES_METHOD → VehicleStickers.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- VehicleStickers.ILobbyContext — DECLARES_METHOD → VehicleStickers.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- VehicleStickers.ILobbyContext — DECLARES_METHOD → VehicleStickers.ILobbyContext.getBattlesCount (Runtime class dictionary)
- VehicleStickers.ILobbyContext — DECLARES_METHOD → VehicleStickers.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- VehicleStickers.ILobbyContext — DECLARES_METHOD → VehicleStickers.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- VehicleStickers.ILobbyContext — DECLARES_METHOD → VehicleStickers.ILobbyContext.getCredentials (Runtime class dictionary)
- VehicleStickers.ILobbyContext — DECLARES_METHOD → VehicleStickers.ILobbyContext.getGuiCtx (Runtime class dictionary)
- VehicleStickers.ILobbyContext — DECLARES_METHOD → VehicleStickers.ILobbyContext.getPeripheryName (Runtime class dictionary)
- VehicleStickers.ILobbyContext — DECLARES_METHOD → VehicleStickers.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- VehicleStickers.ILobbyContext — DECLARES_METHOD → VehicleStickers.ILobbyContext.getRegionCode (Runtime class dictionary)
- VehicleStickers.ILobbyContext — DECLARES_METHOD → VehicleStickers.ILobbyContext.getServerSettings (Runtime class dictionary)
- VehicleStickers.ILobbyContext — DECLARES_METHOD → VehicleStickers.ILobbyContext.isAccountComplete (Runtime class dictionary)
- VehicleStickers.ILobbyContext — DECLARES_METHOD → VehicleStickers.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- VehicleStickers.ILobbyContext — DECLARES_METHOD → VehicleStickers.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- VehicleStickers.ILobbyContext — DECLARES_METHOD → VehicleStickers.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- VehicleStickers.ILobbyContext — DECLARES_METHOD → VehicleStickers.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- VehicleStickers.ILobbyContext — DECLARES_METHOD → VehicleStickers.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- VehicleStickers.ILobbyContext — DECLARES_METHOD → VehicleStickers.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- VehicleStickers.ILobbyContext — DECLARES_METHOD → VehicleStickers.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- VehicleStickers.ILobbyContext — DECLARES_METHOD → VehicleStickers.ILobbyContext.setAccountComplete (Runtime class dictionary)
- VehicleStickers.ILobbyContext — DECLARES_METHOD → VehicleStickers.ILobbyContext.setCredentials (Runtime class dictionary)
- VehicleStickers.ILobbyContext — DECLARES_METHOD → VehicleStickers.ILobbyContext.setServerSettings (Runtime class dictionary)
- VehicleStickers.ILobbyContext — DECLARES_METHOD → VehicleStickers.ILobbyContext.update (Runtime class dictionary)
- VehicleStickers.ILobbyContext — DECLARES_METHOD → VehicleStickers.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- VehicleStickers.ILobbyContext — DECLARES_METHOD → VehicleStickers.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- VehicleStickers.ILobbyContext — DECLARES_PROPERTY → VehicleStickers.ILobbyContext.collectUiStats (Runtime property descriptor)
- VehicleStickers.ILobbyContext — DECLARES_PROPERTY → VehicleStickers.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- VehicleStickers.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleStickers.InscriptionStickerPack — DECLARES_METHOD → VehicleStickers.InscriptionStickerPack._convertToParams (Runtime class dictionary)
- VehicleStickers.InscriptionStickerPack — DECLARES_METHOD → VehicleStickers.InscriptionStickerPack._getStickerAttributes (Runtime class dictionary)
- VehicleStickers.InscriptionStickerPack — DECLARES_METHOD → VehicleStickers.InscriptionStickerPack._getStickerSize (Runtime class dictionary)
- VehicleStickers.InscriptionStickerPack — DECLARES_METHOD → VehicleStickers.InscriptionStickerPack.bind (Runtime class dictionary)
- VehicleStickers.InscriptionStickerPack — INHERITS → VehicleStickers.StickerPack (Runtime class __bases__)
- VehicleStickers.InsigniaStickerPack — DECLARES_METHOD → VehicleStickers.InsigniaStickerPack._convertToCounter (Runtime class dictionary)
- VehicleStickers.InsigniaStickerPack — DECLARES_METHOD → VehicleStickers.InsigniaStickerPack._convertToInsignia (Runtime class dictionary)
- VehicleStickers.InsigniaStickerPack — DECLARES_METHOD → VehicleStickers.InsigniaStickerPack._getDefaultParams (Runtime class dictionary)
- VehicleStickers.InsigniaStickerPack — DECLARES_METHOD → VehicleStickers.InsigniaStickerPack._getStickerAttributes (Runtime class dictionary)
- VehicleStickers.InsigniaStickerPack — DECLARES_METHOD → VehicleStickers.InsigniaStickerPack._isValidComponentIdx (Runtime class dictionary)
- VehicleStickers.InsigniaStickerPack — DECLARES_METHOD → VehicleStickers.InsigniaStickerPack.attach (Runtime class dictionary)
- VehicleStickers.InsigniaStickerPack — DECLARES_METHOD → VehicleStickers.InsigniaStickerPack.bind (Runtime class dictionary)
- VehicleStickers.InsigniaStickerPack — DECLARES_METHOD → VehicleStickers.InsigniaStickerPack.setInsigniaRank (Runtime class dictionary)
- VehicleStickers.InsigniaStickerPack — DECLARES_METHOD → VehicleStickers.InsigniaStickerPack.update (Runtime class dictionary)
- VehicleStickers.InsigniaStickerPack — INHERITS → VehicleStickers.StickerPack (Runtime class __bases__)
- VehicleStickers.Insignia — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleStickers.ModelStickers — DECLARES_METHOD → VehicleStickers.ModelStickers.addDamageSticker (Runtime class dictionary)
- VehicleStickers.ModelStickers — DECLARES_METHOD → VehicleStickers.ModelStickers.attachInsigniaSticker (Runtime class dictionary)
- VehicleStickers.ModelStickers — DECLARES_METHOD → VehicleStickers.ModelStickers.attachStickers (Runtime class dictionary)
- VehicleStickers.ModelStickers — DECLARES_METHOD → VehicleStickers.ModelStickers.bindReceiver (Runtime class dictionary)
- VehicleStickers.ModelStickers — DECLARES_METHOD → VehicleStickers.ModelStickers.delDamageSticker (Runtime class dictionary)
- VehicleStickers.ModelStickers — DECLARES_METHOD → VehicleStickers.ModelStickers.detachStickers (Runtime class dictionary)
- VehicleStickers.ModelStickers — DECLARES_METHOD → VehicleStickers.ModelStickers.setAlpha (Runtime class dictionary)
- VehicleStickers.ModelStickers — DECLARES_METHOD → VehicleStickers.ModelStickers.unbindReceiver (Runtime class dictionary)
- VehicleStickers.ModelStickers — DECLARES_METHOD → VehicleStickers.ModelStickers.updateClanSticker (Runtime class dictionary)
- VehicleStickers.ModelStickers — DECLARES_METHOD → VehicleStickers.ModelStickers.updateInsigniaSticker (Runtime class dictionary)
- VehicleStickers.ModelStickers — DECLARES_PROPERTY → VehicleStickers.ModelStickers.partIdx (Runtime property descriptor)
- VehicleStickers.ModelStickers — DECLARES_PROPERTY → VehicleStickers.ModelStickers.partIdxOverriden (Runtime property descriptor)
- VehicleStickers.ModelStickers — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleStickers.Outfit — DECLARES_METHOD → VehicleStickers.Outfit._Outfit__getTypeRegions (Runtime class dictionary)
- VehicleStickers.Outfit — DECLARES_METHOD → VehicleStickers.Outfit._construct (Runtime class dictionary)
- VehicleStickers.Outfit — DECLARES_METHOD → VehicleStickers.Outfit._validateVehicle (Runtime class dictionary)
- VehicleStickers.Outfit — DECLARES_METHOD → VehicleStickers.Outfit.adjust (Runtime class dictionary)
- VehicleStickers.Outfit — DECLARES_METHOD → VehicleStickers.Outfit.clear (Runtime class dictionary)
- VehicleStickers.Outfit — DECLARES_METHOD → VehicleStickers.Outfit.containers (Runtime class dictionary)
- VehicleStickers.Outfit — DECLARES_METHOD → VehicleStickers.Outfit.copy (Runtime class dictionary)
- VehicleStickers.Outfit — DECLARES_METHOD → VehicleStickers.Outfit.customizationDisplayType (Runtime class dictionary)
- VehicleStickers.Outfit — DECLARES_METHOD → VehicleStickers.Outfit.diff (Runtime class dictionary)
- VehicleStickers.Outfit — DECLARES_METHOD → VehicleStickers.Outfit.discard (Runtime class dictionary)
- VehicleStickers.Outfit — DECLARES_METHOD → VehicleStickers.Outfit.getContainer (Runtime class dictionary)
- VehicleStickers.Outfit — DECLARES_METHOD → VehicleStickers.Outfit.has (Runtime class dictionary)
- VehicleStickers.Outfit — DECLARES_METHOD → VehicleStickers.Outfit.invalidate (Runtime class dictionary)
- VehicleStickers.Outfit — DECLARES_METHOD → VehicleStickers.Outfit.invalidateItemsCounter (Runtime class dictionary)
- VehicleStickers.Outfit — DECLARES_METHOD → VehicleStickers.Outfit.isEmpty (Runtime class dictionary)
- VehicleStickers.Outfit — DECLARES_METHOD → VehicleStickers.Outfit.isEqual (Runtime class dictionary)
- VehicleStickers.Outfit — DECLARES_METHOD → VehicleStickers.Outfit.items (Runtime class dictionary)
- VehicleStickers.Outfit — DECLARES_METHOD → VehicleStickers.Outfit.itemsFull (Runtime class dictionary)
- VehicleStickers.Outfit — DECLARES_METHOD → VehicleStickers.Outfit.pack (Runtime class dictionary)
- VehicleStickers.Outfit — DECLARES_METHOD → VehicleStickers.Outfit.patch (Runtime class dictionary)
- VehicleStickers.Outfit — DECLARES_METHOD → VehicleStickers.Outfit.removePreview (Runtime class dictionary)
- VehicleStickers.Outfit — DECLARES_METHOD → VehicleStickers.Outfit.removeStyle (Runtime class dictionary)
- VehicleStickers.Outfit — DECLARES_METHOD → VehicleStickers.Outfit.setContainer (Runtime class dictionary)
- VehicleStickers.Outfit — DECLARES_METHOD → VehicleStickers.Outfit.setProgressionLevel (Runtime class dictionary)
- VehicleStickers.Outfit — DECLARES_METHOD → VehicleStickers.Outfit.setSerialNumber (Runtime class dictionary)
- VehicleStickers.Outfit — DECLARES_METHOD → VehicleStickers.Outfit.slots (Runtime class dictionary)
- VehicleStickers.Outfit — DECLARES_METHOD → VehicleStickers.Outfit.slotsData (Runtime class dictionary)
- VehicleStickers.Outfit — DECLARES_PROPERTY → VehicleStickers.Outfit.chassis (Runtime property descriptor)
- VehicleStickers.Outfit — DECLARES_PROPERTY → VehicleStickers.Outfit.gun (Runtime property descriptor)
- VehicleStickers.Outfit — DECLARES_PROPERTY → VehicleStickers.Outfit.hull (Runtime property descriptor)
- VehicleStickers.Outfit — DECLARES_PROPERTY → VehicleStickers.Outfit.id (Runtime property descriptor)
- VehicleStickers.Outfit — DECLARES_PROPERTY → VehicleStickers.Outfit.itemsCounter (Runtime property descriptor)
- VehicleStickers.Outfit — DECLARES_PROPERTY → VehicleStickers.Outfit.misc (Runtime property descriptor)
- VehicleStickers.Outfit — DECLARES_PROPERTY → VehicleStickers.Outfit.modelsSet (Runtime property descriptor)
- VehicleStickers.Outfit — DECLARES_PROPERTY → VehicleStickers.Outfit.originalCustomizationDisplayType (Runtime property descriptor)
- VehicleStickers.Outfit — DECLARES_PROPERTY → VehicleStickers.Outfit.progressionLevel (Runtime property descriptor)
- VehicleStickers.Outfit — DECLARES_PROPERTY → VehicleStickers.Outfit.serialNumber (Runtime property descriptor)
- VehicleStickers.Outfit — DECLARES_PROPERTY → VehicleStickers.Outfit.style (Runtime property descriptor)
- VehicleStickers.Outfit — DECLARES_PROPERTY → VehicleStickers.Outfit.turret (Runtime property descriptor)
- VehicleStickers.Outfit — DECLARES_PROPERTY → VehicleStickers.Outfit.vehicleCD (Runtime property descriptor)
- VehicleStickers.Outfit — INHERITS → gui.shared.gui_items.gui_item.HasStrCD (Runtime class __bases__)
- VehicleStickers.PersonalNumStickerPack — DECLARES_METHOD → VehicleStickers.PersonalNumStickerPack._convertToParams (Runtime class dictionary)
- VehicleStickers.PersonalNumStickerPack — DECLARES_METHOD → VehicleStickers.PersonalNumStickerPack._getStickerSize (Runtime class dictionary)
- VehicleStickers.PersonalNumStickerPack — DECLARES_METHOD → VehicleStickers.PersonalNumStickerPack.attach (Runtime class dictionary)
- VehicleStickers.PersonalNumStickerPack — DECLARES_METHOD → VehicleStickers.PersonalNumStickerPack.bind (Runtime class dictionary)
- VehicleStickers.PersonalNumStickerPack — INHERITS → VehicleStickers.StickerPack (Runtime class __bases__)
- VehicleStickers.SlotMarkerComponent — DECLARES_PROPERTY → VehicleStickers.SlotMarkerComponent.slotName (Runtime property descriptor)
- VehicleStickers.SlotMarkerComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- VehicleStickers.SlotTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleStickers.StickerAttributes — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleStickers.StickerPack — DECLARES_METHOD → VehicleStickers.StickerPack._getStickerAttributes (Runtime class dictionary)
- VehicleStickers.StickerPack — DECLARES_METHOD → VehicleStickers.StickerPack._getStickerSize (Runtime class dictionary)
- VehicleStickers.StickerPack — DECLARES_METHOD → VehicleStickers.StickerPack._isValidComponentIdx (Runtime class dictionary)
- VehicleStickers.StickerPack — DECLARES_METHOD → VehicleStickers.StickerPack._useTexture (Runtime class dictionary)
- VehicleStickers.StickerPack — DECLARES_METHOD → VehicleStickers.StickerPack.attach (Runtime class dictionary)
- VehicleStickers.StickerPack — DECLARES_METHOD → VehicleStickers.StickerPack.bind (Runtime class dictionary)
- VehicleStickers.StickerPack — DECLARES_METHOD → VehicleStickers.StickerPack.detach (Runtime class dictionary)
- VehicleStickers.StickerPack — DECLARES_METHOD → VehicleStickers.StickerPack.getData (Runtime class dictionary)
- VehicleStickers.StickerPack — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleStickers.TankNodeNames — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleStickers.TankPartIndexes — DECLARES_METHOD → VehicleStickers.TankPartIndexes.getName (Runtime class dictionary)
- VehicleStickers.TankPartIndexes — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleStickers.TankPartNames — DECLARES_METHOD → VehicleStickers.TankPartNames.getActualNodeNameByPartName (Runtime class dictionary)
- VehicleStickers.TankPartNames — DECLARES_METHOD → VehicleStickers.TankPartNames.getIdx (Runtime class dictionary)
- VehicleStickers.TankPartNames — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleStickers.VEHICLE_HIT_EFFECT — DECLARES_METHOD → VehicleStickers.VEHICLE_HIT_EFFECT.getEffectGroup (Runtime class dictionary)
- VehicleStickers.VehicleStickersSystem — DECLARES_METHOD → VehicleStickers.VehicleStickersSystem.getReceiverId (Runtime class dictionary)
- VehicleStickers.VehicleStickersSystem — DECLARES_METHOD → VehicleStickers.VehicleStickersSystem.update (Runtime class dictionary)
- VehicleStickers.VehicleStickersSystem — INHERITS → CGF.System (Runtime class __bases__)
- VehicleStickers.VehicleStickers — DECLARES_METHOD → VehicleStickers.VehicleStickers._VehicleStickers__addChildPartDamageSticker (Runtime class dictionary)
- VehicleStickers.VehicleStickers — DECLARES_METHOD → VehicleStickers.VehicleStickers._VehicleStickers__addDamageStickerGO (Runtime class dictionary)
- VehicleStickers.VehicleStickers — DECLARES_METHOD → VehicleStickers.VehicleStickers._VehicleStickers__addParametrizedDamageSticker (Runtime class dictionary)
- VehicleStickers.VehicleStickers — DECLARES_METHOD → VehicleStickers.VehicleStickers._VehicleStickers__delParametrizedDamageSticker (Runtime class dictionary)
- VehicleStickers.VehicleStickers — DECLARES_METHOD → VehicleStickers.VehicleStickers._VehicleStickers__getDamageStickerGoByNetworkId (Runtime class dictionary)
- VehicleStickers.VehicleStickers — DECLARES_METHOD → VehicleStickers.VehicleStickers._VehicleStickers__getInsigniaAttachNode (Runtime class dictionary)
- VehicleStickers.VehicleStickers — DECLARES_METHOD → VehicleStickers.VehicleStickers._VehicleStickers__getSlotGoByComponentIdx (Runtime class dictionary)
- VehicleStickers.VehicleStickers — DECLARES_METHOD → VehicleStickers.VehicleStickers._VehicleStickers__setAlpha (Runtime class dictionary)
- VehicleStickers.VehicleStickers — DECLARES_METHOD → VehicleStickers.VehicleStickers._VehicleStickers__setShow (Runtime class dictionary)
- VehicleStickers.VehicleStickers — DECLARES_METHOD → VehicleStickers.VehicleStickers._createComponentSlots (Runtime class dictionary)
- VehicleStickers.VehicleStickers — DECLARES_METHOD → VehicleStickers.VehicleStickers._createDebugStickerPacks (Runtime class dictionary)
- VehicleStickers.VehicleStickers — DECLARES_METHOD → VehicleStickers.VehicleStickers._createGunSlots (Runtime class dictionary)
- VehicleStickers.VehicleStickers — DECLARES_METHOD → VehicleStickers.VehicleStickers._createStickerPacks (Runtime class dictionary)
- VehicleStickers.VehicleStickers — DECLARES_METHOD → VehicleStickers.VehicleStickers._filterClanEmblems (Runtime class dictionary)
- VehicleStickers.VehicleStickers — DECLARES_METHOD → VehicleStickers.VehicleStickers._hasModelsSetClanSlots (Runtime class dictionary)
- VehicleStickers.VehicleStickers — DECLARES_METHOD → VehicleStickers.VehicleStickers._mtvm_original_createStickerPacks (Runtime class dictionary)
- VehicleStickers.VehicleStickers — DECLARES_METHOD → VehicleStickers.VehicleStickers.addDamageSticker (Runtime class dictionary)
- VehicleStickers.VehicleStickers — DECLARES_METHOD → VehicleStickers.VehicleStickers.attach (Runtime class dictionary)
- VehicleStickers.VehicleStickers — DECLARES_METHOD → VehicleStickers.VehicleStickers.attachInsigniaReceiverStickers (Runtime class dictionary)
- VehicleStickers.VehicleStickers — DECLARES_METHOD → VehicleStickers.VehicleStickers.bindReceiver (Runtime class dictionary)
- VehicleStickers.VehicleStickers — DECLARES_METHOD → VehicleStickers.VehicleStickers.delDamageSticker (Runtime class dictionary)
- VehicleStickers.VehicleStickers — DECLARES_METHOD → VehicleStickers.VehicleStickers.detach (Runtime class dictionary)
- VehicleStickers.VehicleStickers — DECLARES_METHOD → VehicleStickers.VehicleStickers.getCurrentInsigniaRank (Runtime class dictionary)
- VehicleStickers.VehicleStickers — DECLARES_METHOD → VehicleStickers.VehicleStickers.getStickerPack (Runtime class dictionary)
- VehicleStickers.VehicleStickers — DECLARES_METHOD → VehicleStickers.VehicleStickers.processPendingDamageStickers (Runtime class dictionary)
- VehicleStickers.VehicleStickers — DECLARES_METHOD → VehicleStickers.VehicleStickers.setClanID (Runtime class dictionary)
- VehicleStickers.VehicleStickers — DECLARES_METHOD → VehicleStickers.VehicleStickers.setInsigniaRank (Runtime class dictionary)
- VehicleStickers.VehicleStickers — DECLARES_METHOD → VehicleStickers.VehicleStickers.unbindReceiver (Runtime class dictionary)
- VehicleStickers.VehicleStickers — DECLARES_PROPERTY → VehicleStickers.VehicleStickers.alpha (Runtime property descriptor)
- VehicleStickers.VehicleStickers — DECLARES_PROPERTY → VehicleStickers.VehicleStickers.show (Runtime property descriptor)
- VehicleStickers.VehicleStickers — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleStickers._CounterParams — DECLARES_METHOD → VehicleStickers._CounterParams._asdict (Runtime class dictionary)
- VehicleStickers._CounterParams — DECLARES_METHOD → VehicleStickers._CounterParams._make (Runtime class dictionary)
- VehicleStickers._CounterParams — DECLARES_METHOD → VehicleStickers._CounterParams._replace (Runtime class dictionary)
- VehicleStickers._CounterParams — DECLARES_PROPERTY → VehicleStickers._CounterParams.alphabet (Runtime property descriptor)
- VehicleStickers._CounterParams — DECLARES_PROPERTY → VehicleStickers._CounterParams.atlas (Runtime property descriptor)
- VehicleStickers._CounterParams — DECLARES_PROPERTY → VehicleStickers._CounterParams.mirror (Runtime property descriptor)
- VehicleStickers._CounterParams — INHERITS → __builtin__.tuple (Runtime class __bases__)
- VehicleStickers._PersonalNumberTexParams — DECLARES_METHOD → VehicleStickers._PersonalNumberTexParams._asdict (Runtime class dictionary)
- VehicleStickers._PersonalNumberTexParams — DECLARES_METHOD → VehicleStickers._PersonalNumberTexParams._make (Runtime class dictionary)
- VehicleStickers._PersonalNumberTexParams — DECLARES_METHOD → VehicleStickers._PersonalNumberTexParams._replace (Runtime class dictionary)
- VehicleStickers._PersonalNumberTexParams — DECLARES_PROPERTY → VehicleStickers._PersonalNumberTexParams.digitsCount (Runtime property descriptor)
- VehicleStickers._PersonalNumberTexParams — DECLARES_PROPERTY → VehicleStickers._PersonalNumberTexParams.fontMask (Runtime property descriptor)
- VehicleStickers._PersonalNumberTexParams — DECLARES_PROPERTY → VehicleStickers._PersonalNumberTexParams.text (Runtime property descriptor)
- VehicleStickers._PersonalNumberTexParams — DECLARES_PROPERTY → VehicleStickers._PersonalNumberTexParams.textureMap (Runtime property descriptor)
- VehicleStickers._PersonalNumberTexParams — DECLARES_PROPERTY → VehicleStickers._PersonalNumberTexParams.textureName (Runtime property descriptor)
- VehicleStickers._PersonalNumberTexParams — INHERITS → __builtin__.tuple (Runtime class __bases__)
- VehicleStickers._StickerSlotPair — DECLARES_METHOD → VehicleStickers._StickerSlotPair._asdict (Runtime class dictionary)
- VehicleStickers._StickerSlotPair — DECLARES_METHOD → VehicleStickers._StickerSlotPair._make (Runtime class dictionary)
- VehicleStickers._StickerSlotPair — DECLARES_METHOD → VehicleStickers._StickerSlotPair._replace (Runtime class dictionary)
- VehicleStickers._StickerSlotPair — DECLARES_PROPERTY → VehicleStickers._StickerSlotPair.componentSlot (Runtime property descriptor)
- VehicleStickers._StickerSlotPair — DECLARES_PROPERTY → VehicleStickers._StickerSlotPair.emissionParams (Runtime property descriptor)
- VehicleStickers._StickerSlotPair — DECLARES_PROPERTY → VehicleStickers._StickerSlotPair.stickerParams (Runtime property descriptor)
- VehicleStickers._StickerSlotPair — INHERITS → __builtin__.tuple (Runtime class __bases__)
- VehicleStickers._TextureParams — DECLARES_METHOD → VehicleStickers._TextureParams._asdict (Runtime class dictionary)
- VehicleStickers._TextureParams — DECLARES_METHOD → VehicleStickers._TextureParams._make (Runtime class dictionary)
- VehicleStickers._TextureParams — DECLARES_METHOD → VehicleStickers._TextureParams._replace (Runtime class dictionary)
- VehicleStickers._TextureParams — DECLARES_PROPERTY → VehicleStickers._TextureParams.bumpTextureName (Runtime property descriptor)
- VehicleStickers._TextureParams — DECLARES_PROPERTY → VehicleStickers._TextureParams.mirror (Runtime property descriptor)
- VehicleStickers._TextureParams — DECLARES_PROPERTY → VehicleStickers._TextureParams.textureName (Runtime property descriptor)
- VehicleStickers._TextureParams — INHERITS → __builtin__.tuple (Runtime class __bases__)
- VehicleStickers.chain — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleStickers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- VehicleStickers — IMPORTS → BattleReplay (Runtime module namespace reference)
- VehicleStickers — IMPORTS → BigWorld (Runtime module namespace reference)
- VehicleStickers — IMPORTS → CGF (Runtime module namespace reference)
- VehicleStickers — IMPORTS → GenericComponents (Runtime module namespace reference)
- VehicleStickers — IMPORTS → GpuDecals (Runtime module namespace reference)
- VehicleStickers — IMPORTS → Math (Runtime module namespace reference)
- VehicleStickers — IMPORTS → cgf_modules.game_events (Runtime module namespace reference)
- VehicleStickers — IMPORTS → cgf_network (Runtime module namespace reference)
- VehicleStickers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- VehicleStickers — IMPORTS → imghdr (Runtime module namespace reference)
- VehicleStickers — IMPORTS → items (Runtime module namespace reference)
- VehicleStickers — IMPORTS → logging (Runtime module namespace reference)
- VehicleStickers — IMPORTS → math (Runtime module namespace reference)
- VehicleStickers — IMPORTS → math_utils (Runtime module namespace reference)
- VehicleStickers — IMPORTS → typing (Runtime module namespace reference)
- VehicleStickers — IMPORTS → vehicle_systems.stricted_loading (Runtime module namespace reference)
- VehicleStickers — IMPORTS → vehicle_systems.vehicle_composition (Runtime module namespace reference)
- VehicleStickers — IMPORTS → weakref (Runtime module namespace reference)
- VehicleStickers — IMPORTS → wrapped_options (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:51Z | runtime_introspection | Read-only REPL inventory: 266 symbols and 267 relationships.
