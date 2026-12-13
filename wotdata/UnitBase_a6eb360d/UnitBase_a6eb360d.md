# UnitBase runtime API

- Module: UnitBase
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:17Z
- Symbols: 214
- Resources: 0

## Runtime symbols

### UnitBase

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 103, 
  "attribute_names": [
    "BATTLE_MODE_VEHICLE_TAGS", 
    "BadgesCommon", 
    "BaseUnitRosterSlot", 
    "BattleRoyaleRoster", 
    "BitfieldHelper", 
    "CLIENT_UNIT_CMD", 
    "CMD_NAMES", 
    "ClanBattleExtrasHandler", 
    "EXTRAS_HANDLER_TYPE", 
    "EXTRAS_HANDLER_TYPE_TO_HANDLER", 
    "EmptyExtrasHandler", 
    "EpicRoster", 
    "EventRoster", 
    "ExternalExtrasHandler", 
    "FORCED_CLIENT_UNIT_CMDS", 
    "INFINITY_ESTIMATED_TIME", 
    "INVITATION_TYPE", 
    "INV_ID_CLEAR_VEHICLE", 
    "LEADER_SLOT", 
    "LOG_DEBUG", 
    "LOG_DEBUG_DEV", 
    "MAX_UNIT_ROSTER_ELEMENTS", 
    "MapBoxRoster", 
    "OK", 
    "OpsUnpacker", 
    "PREBATTLE_TYPE", 
    "PREBATTLE_TYPE_BY_UNIT_MGR_ROSTER", 
    "PREBATTLE_TYPE_BY_UNIT_MGR_ROSTER_EXT", 
    "PREBATTLE_TYPE_TO_UNIT_ASSEMBLER", 
    "ProfileVehicle", 
    "QUEUE_TYPE", 
    "QUEUE_TYPE_BY_UNIT_MGR_ROSTER", 
    "ROSTER_TYPE", 
    "ROSTER_TYPE_TO_CLASS", 
    "SpecRoster", 
    "SquadExtrasHandler", 
    "SquadRoster", 
    "TYPE_CHECKING", 
    "UNDEFINED_ESTIMATED_TIME", 
    "UNIT_ASSEMBLER_IMPL_IDS", 
    "UNIT_ASSEMBLER_IMPL_NAMES", 
    "UNIT_ASSEMBLER_IMPL_TO_CONFIG", 
    "UNIT_BROWSER_CMD", 
    "UNIT_BROWSER_ERROR", 
    "UNIT_BROWSER_TYPE", 
    "UNIT_BROWSER_TYPE_NAMES", 
    "UNIT_CONFIRMATION_WAIT_TIME", 
    "UNIT_CREATE_TYPE", 
    "UNIT_ERROR", 
    "UNIT_ERROR_NAMES", 
    "UNIT_FLAGS", 
    "UNIT_MGR_FLAGS", 
    "UNIT_MGR_FLAGS_TO_INVITATION_TYPE", 
    "UNIT_MGR_FLAGS_TO_PREBATTLE_TYPE", 
    "UNIT_MGR_FLAGS_TO_UNIT_MGR_ENTITY_NAME", 
    "UNIT_MGR_STATE", 
    "UNIT_NOTIFY_CMD", 
    "UNIT_NOTIFY_ID", 
    "UNIT_OP", 
    "UNIT_PUBLISHER_ERROR", 
    "UNIT_ROLE", 
    "UNIT_ROLE_NAMES", 
    "UNIT_SLOT", 
    "UNIT_STATE_NAMES", 
    "UnitAssemblerImplType", 
    "UnitAssemblerSearchFlags", 
    "UnitBase", 
    "UnitPlayerDataKey", 
    "UnitRoster", 
    "UnitVehicle", 
    "VEHICLE_CLASS_INDICES", 
    "VEHICLE_CLASS_SPG", 
    "VEHICLE_TAGS_GROUP_BY_UNIT_MGR_FLAGS", 
    "_BAD_CLASS_INDEX", 
    "_entityNameFromFlags", 
    "_invitationTypeFromFlags", 
    "_prebattleTypeFromFlags", 
    "_tagsFromFlags", 
    "_unitAssemblerTypeFromFlags", 
    "absolute_import", 
    "buildNamesDict", 
    "copy", 
    "extendTiersFilter", 
    "initOpsFormatDef", 
    "listvalues", 
    "namedtuple", 
    "packPascalString", 
    "pickle", 
    "reprBitMaskFromDict", 
    "struct", 
    "typing", 
    "unpackPascalString", 
    "vehicles", 
    "viewitems", 
    "viewvalues", 
    "weakref", 
    "xrange"
  ]
}

### UnitBase.BadgesCommon

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_BADGES_EXTRA_INFO", 
    "_BADGE_IDS", 
    "_BADGE_IDS_LEN_FORMAT", 
    "_getBadgeIDsFormat", 
    "_packLen", 
    "_unpackLen", 
    "getExtraInfo", 
    "packPlayerBadges", 
    "selectedBadgesEmpty", 
    "unpackPlayerBadges"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### UnitBase.BadgesCommon._getBadgeIDsFormat

- Kind: method
- Signature: (badgesLen)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.BadgesCommon"
}

### UnitBase.BadgesCommon._packLen

- Kind: method
- Signature: (lenValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.BadgesCommon"
}

### UnitBase.BadgesCommon._unpackLen

- Kind: method
- Signature: (packedData, offset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.BadgesCommon"
}

### UnitBase.BadgesCommon.getExtraInfo

- Kind: method
- Signature: (account)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.BadgesCommon"
}

### UnitBase.BadgesCommon.packPlayerBadges

- Kind: method
- Signature: (badgesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.BadgesCommon"
}

### UnitBase.BadgesCommon.selectedBadgesEmpty

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.BadgesCommon"
}

### UnitBase.BadgesCommon.unpackPlayerBadges

- Kind: method
- Signature: (packedData, initialOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.BadgesCommon"
}

### UnitBase.BaseUnitRosterSlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "DEFAULT_LEVELS", 
    "DEFAULT_NATIONS", 
    "DEFAULT_VEHICLE_CLASSES", 
    "NATION_MASK_POWER", 
    "VEH_CLASS_MASK_POWER", 
    "_BaseUnitRosterSlot__EXACT_TYPE_PREFIX", 
    "_VEHICLE_MASKS", 
    "_VEHICLE_MASKS_SIZE", 
    "_VEHICLE_TYPE", 
    "_VEHICLE_TYPE_SIZE", 
    "checkVehicle", 
    "getPackSize", 
    "isNationMaskFull", 
    "isVehClassMaskFull", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### UnitBase.BaseUnitRosterSlot.checkVehicle

- Kind: method
- Signature: (self, vehTypeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.BaseUnitRosterSlot"
}

### UnitBase.BaseUnitRosterSlot.getPackSize

- Kind: method
- Signature: (firstByte)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.BaseUnitRosterSlot"
}

### UnitBase.BaseUnitRosterSlot.isNationMaskFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.BaseUnitRosterSlot"
}

### UnitBase.BaseUnitRosterSlot.isVehClassMaskFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.BaseUnitRosterSlot"
}

### UnitBase.BaseUnitRosterSlot.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.BaseUnitRosterSlot"
}

### UnitBase.BaseUnitRosterSlot.unpack

- Kind: method
- Signature: (self, packed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.BaseUnitRosterSlot"
}

### UnitBase.BattleRoyaleRoster

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DEFAULT_SLOT_PACK", 
    "LIMITS_TYPE", 
    "MAX_EMPTY_SLOTS", 
    "MAX_SLOTS", 
    "SLOT_TYPE"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRoster"
  ]
}

### UnitBase.BitfieldHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "bitToFlag", 
    "compare", 
    "isSetBit", 
    "isSetFlag", 
    "setBit", 
    "setFlag", 
    "toggleBit", 
    "toggleFlag", 
    "unsetBit", 
    "unsetFlag", 
    "value"
  ], 
  "bases": []
}

### UnitBase.BitfieldHelper.bitToFlag

- Kind: method
- Signature: (bit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.BitfieldHelper"
}

### UnitBase.BitfieldHelper.compare

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.BitfieldHelper"
}

### UnitBase.BitfieldHelper.isSetBit

- Kind: method
- Signature: (self, bit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.BitfieldHelper"
}

### UnitBase.BitfieldHelper.isSetFlag

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.BitfieldHelper"
}

### UnitBase.BitfieldHelper.setBit

- Kind: method
- Signature: (self, bit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.BitfieldHelper"
}

### UnitBase.BitfieldHelper.setFlag

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.BitfieldHelper"
}

### UnitBase.BitfieldHelper.toggleBit

- Kind: method
- Signature: (self, bit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.BitfieldHelper"
}

### UnitBase.BitfieldHelper.toggleFlag

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.BitfieldHelper"
}

### UnitBase.BitfieldHelper.unsetBit

- Kind: method
- Signature: (self, bit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.BitfieldHelper"
}

### UnitBase.BitfieldHelper.unsetFlag

- Kind: method
- Signature: (self, flag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.BitfieldHelper"
}

### UnitBase.BitfieldHelper.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "UnitBase.BitfieldHelper"
}

### UnitBase.CLIENT_UNIT_CMD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "ASSIGN_UNIT_MEMBER", 
    "CHANGE_FUN_EVENT_ID", 
    "CLOSE_UNIT_SLOT", 
    "FIT_UNIT_MEMBER", 
    "GIVE_LEADERSHIP", 
    "KICK_UNIT_PLAYER", 
    "LEAVE_UNIT", 
    "LOCK_UNIT", 
    "NONE", 
    "OPEN_UNIT", 
    "REASSIGN_UNIT_MEMBER", 
    "SET_ARENA_TYPE", 
    "SET_COMP7_LIGHT_SQUAD_SIZE", 
    "SET_GAMEPLAYS_MASK", 
    "SET_LS_UNIT_DIFFICULTY_LEVEL", 
    "SET_ROSTER_SLOT", 
    "SET_SQUAD_SIZE", 
    "SET_UNIT_COMMENT", 
    "SET_UNIT_DEV_MODE", 
    "SET_UNIT_MEMBER", 
    "SET_UNIT_MEMBER_READY", 
    "SET_UNIT_VEHICLE", 
    "SET_UNIT_VEHICLE_TYPE", 
    "SET_VEHICLE_LIST", 
    "START_AUTO_SEARCH", 
    "START_UNIT_BATTLE", 
    "STOP_AUTO_SEARCH", 
    "STOP_UNIT_BATTLE"
  ], 
  "bases": []
}

### UnitBase.ClanBattleExtrasHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "new", 
    "updateUnitExtras"
  ], 
  "bases": [
    "unit_helpers.ExtrasHandler.SimpleExtrasHandler"
  ]
}

### UnitBase.ClanBattleExtrasHandler.new

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.ClanBattleExtrasHandler"
}

### UnitBase.ClanBattleExtrasHandler.updateUnitExtras

- Kind: method
- Signature: (self, extras, updateStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.ClanBattleExtrasHandler"
}

### UnitBase.EXTRAS_HANDLER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "EMPTY", 
    "EXTERNAL", 
    "SPEC_BATTLE", 
    "SQUAD"
  ], 
  "bases": []
}

### UnitBase.EmptyExtrasHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "new", 
    "pack", 
    "reset", 
    "unpack", 
    "updateUnitExtras"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### UnitBase.EmptyExtrasHandler.new

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.EmptyExtrasHandler"
}

### UnitBase.EmptyExtrasHandler.pack

- Kind: method
- Signature: (self, extras)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.EmptyExtrasHandler"
}

### UnitBase.EmptyExtrasHandler.reset

- Kind: method
- Signature: (self, extras)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.EmptyExtrasHandler"
}

### UnitBase.EmptyExtrasHandler.unpack

- Kind: method
- Signature: (self, extrasStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.EmptyExtrasHandler"
}

### UnitBase.EmptyExtrasHandler.updateUnitExtras

- Kind: method
- Signature: (self, extras, updateStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.EmptyExtrasHandler"
}

### UnitBase.EpicRoster

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "DEFAULT_SLOT_PACK", 
    "LIMITS_TYPE", 
    "MAX_EMPTY_SLOTS", 
    "MAX_SLOTS", 
    "MAX_VEHICLES", 
    "MIN_VEHICLES", 
    "SLOT_TYPE"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRoster"
  ]
}

### UnitBase.EventRoster

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DEFAULT_SLOT_PACK", 
    "LIMITS_TYPE", 
    "MAX_EMPTY_SLOTS", 
    "MAX_SLOTS", 
    "SLOT_TYPE"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRoster"
  ]
}

### UnitBase.ExternalExtrasHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "new"
  ], 
  "bases": [
    "unit_helpers.ExtrasHandler.SimpleExtrasHandler"
  ]
}

### UnitBase.ExternalExtrasHandler.new

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.ExternalExtrasHandler"
}

### UnitBase.INFINITY_ESTIMATED_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### UnitBase.INVITATION_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "EPIC", 
    "EVENT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "INVITATION_TYPE_FROM_ARENA_BONUS_TYPE_MAPPING", 
    "LAST_STAND", 
    "MAPBOX", 
    "RANGE", 
    "SQUAD", 
    "TYPES_WITH_EXTRA_DATA", 
    "invitationTypeFromArenaBonusType"
  ], 
  "bases": []
}

### UnitBase.INVITATION_TYPE.invitationTypeFromArenaBonusType

- Kind: method
- Signature: (arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.INVITATION_TYPE"
}

### UnitBase.INV_ID_CLEAR_VEHICLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### UnitBase.LEADER_SLOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### UnitBase.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### UnitBase.LOG_DEBUG_DEV

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### UnitBase.MAX_UNIT_ROSTER_ELEMENTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### UnitBase.MapBoxRoster

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DEFAULT_SLOT_PACK", 
    "LIMITS_TYPE", 
    "MAX_EMPTY_SLOTS", 
    "MAX_SLOTS", 
    "SLOT_TYPE"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRoster"
  ]
}

### UnitBase.OK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### UnitBase.OpsUnpacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_appendOp", 
    "_onUnpackedOp", 
    "storeOp", 
    "unpackOps"
  ], 
  "bases": []
}

### UnitBase.OpsUnpacker._appendOp

- Kind: method
- Signature: (self, op, packedArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.OpsUnpacker"
}

### UnitBase.OpsUnpacker._onUnpackedOp

- Kind: method
- Signature: (self, opCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.OpsUnpacker"
}

### UnitBase.OpsUnpacker.storeOp

- Kind: method
- Signature: (self, op, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.OpsUnpacker"
}

### UnitBase.OpsUnpacker.unpackOps

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.OpsUnpacker"
}

### UnitBase.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

### UnitBase.ProfileVehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ProfileVehicle(vehCompDescr, vehOutfitCD, seasonType, marksOnGun, prestigeLevel, stFrags)

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "marksOnGun", 
    "prestigeLevel", 
    "seasonType", 
    "stFrags", 
    "vehCompDescr", 
    "vehOutfitCD"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### UnitBase.ProfileVehicle._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.ProfileVehicle"
}

### UnitBase.ProfileVehicle._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ProfileVehicle object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "UnitBase.ProfileVehicle"
}

### UnitBase.ProfileVehicle._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ProfileVehicle object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "UnitBase.ProfileVehicle"
}

### UnitBase.ProfileVehicle.marksOnGun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "UnitBase.ProfileVehicle"
}

### UnitBase.ProfileVehicle.prestigeLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "UnitBase.ProfileVehicle"
}

### UnitBase.ProfileVehicle.seasonType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "UnitBase.ProfileVehicle"
}

### UnitBase.ProfileVehicle.stFrags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "UnitBase.ProfileVehicle"
}

### UnitBase.ProfileVehicle.vehCompDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "UnitBase.ProfileVehicle"
}

### UnitBase.ProfileVehicle.vehOutfitCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "UnitBase.ProfileVehicle"
}

### UnitBase.QUEUE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

### UnitBase.ROSTER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BATTLE_ROYALE_ROSTER", 
    "COMP7_LIGHT_ROSTER", 
    "COMP7_ROSTER", 
    "EPIC_ROSTER", 
    "EVENT_ROSTER", 
    "FALLOUT_CLASSIC_ROSTER", 
    "FALLOUT_MULTITEAM_ROSTER", 
    "FUN_RANDOM_ROSTER", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX_ROSTER", 
    "SPEC_ROSTER", 
    "SQUAD_ROSTER", 
    "STRONGHOLD_ROSTER", 
    "TOURNAMENT_ROSTER", 
    "UNIT_ROSTER", 
    "_MASK"
  ], 
  "bases": []
}

### UnitBase.SpecRoster

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFAULT_SLOT_PACK", 
    "LIMITS_TYPE", 
    "MAX_EMPTY_SLOTS", 
    "MAX_SLOTS", 
    "MAX_UNIT_POINTS_SUM", 
    "SLOT_TYPE"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRoster"
  ]
}

### UnitBase.SquadExtrasHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "unit_helpers.ExtrasHandler.SimpleExtrasHandler"
  ]
}

### UnitBase.SquadRoster

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DEFAULT_SLOT_PACK", 
    "LIMITS_TYPE", 
    "MAX_EMPTY_SLOTS", 
    "MAX_SLOTS", 
    "SLOT_TYPE"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRoster"
  ]
}

### UnitBase.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### UnitBase.UNDEFINED_ESTIMATED_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### UnitBase.UNIT_BROWSER_CMD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "LEFT", 
    "REFRESH", 
    "RIGHT"
  ], 
  "bases": []
}

### UnitBase.UNIT_BROWSER_ERROR

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ACCEPT_CANCELED", 
    "ACCEPT_TIMEOUT", 
    "ALREADY_SUBSCRIBED", 
    "BAD_ACCEPT_CONTEXT", 
    "BAD_ACCOUNT_TYPE", 
    "COOLDOWN", 
    "NOT_SUBSCRIBED", 
    "OK", 
    "PAGING_ERROR", 
    "SEARCH_CANCELED", 
    "SERVICE_UNAVAILABLE", 
    "UNSUBSCRIBED"
  ], 
  "bases": []
}

### UnitBase.UNIT_BROWSER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "NOT_RATED_UNITS"
  ], 
  "bases": []
}

### UnitBase.UNIT_CONFIRMATION_WAIT_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### UnitBase.UNIT_CREATE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DEFAULT", 
    "EVENT", 
    "EXPOSED_TYPES", 
    "FALLOUT", 
    "SQUAD"
  ], 
  "bases": []
}

### UnitBase.UNIT_ERROR

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 116, 
  "attribute_names": [
    "ACCOUNT_BANNED", 
    "ACCOUNT_RESTORED", 
    "ADD_MEMBER_FAIL", 
    "ADD_PLAYER_FAIL", 
    "ALREADY_INVITED", 
    "ALREADY_IN_SLOT", 
    "ALREADY_JOINED_UNIT", 
    "ASSIGN_MEMBER_FAIL", 
    "ASYNC_CALL_FAILED", 
    "BAD_ACCOUNT_TYPE", 
    "BAD_ARENA_BONUS_TYPE", 
    "BAD_CLAN", 
    "BAD_DIVISION", 
    "BAD_FALLOUT_TYPE", 
    "BAD_JOINING_ACC", 
    "BAD_PARAMS", 
    "BAD_POINTS_SUM", 
    "BAD_ROSTER_PACK", 
    "BAD_SLOT_IDX", 
    "BAD_VEHICLES_SET", 
    "BAD_VEHICLE_LEVEL", 
    "BAD_VEHICLE_TYPE", 
    "BAD_WGSH_CMD", 
    "CANNOT_LEAD", 
    "CANT_CHANGE_DIVISION", 
    "CANT_FIND_UNIT_MGR", 
    "CANT_INVITE", 
    "CANT_PICK_LEADER", 
    "CLAN_CHANGED", 
    "COMP7_QUALIFICATION", 
    "COOLDOWN", 
    "EXPIRED_PLAY_LIMITS", 
    "EXPIRED_PLAY_LIMITS_TO_COMMANDER", 
    "EXTERNAL_UNIT_NOT_ENABLED", 
    "FAIL_EXT_ACCOUNT_CALL", 
    "FAIL_EXT_BATTLE_MGR_CALL", 
    "FAIL_EXT_UNIT_MGR_CALL", 
    "FAIL_EXT_UNIT_QUEUE_CALL", 
    "FAIL_EXT_UNIT_QUEUE_START", 
    "FAIL_UNIT_METHOD", 
    "FORT_BATTLE_END", 
    "GET_READY_VEHICLE_FAIL", 
    "GET_VEHICLE_FAIL", 
    "HAS_IN_ARENA_MEMBERS", 
    "INSUFFICIENT_ROLE", 
    "INVALID_ACCOUNT", 
    "INVITE_REMOVED", 
    "JOIN_CTX_LOCK", 
    "KICKED_CANDIDATE", 
    "KICKED_PLAYER", 
    "KICKED_PLAYER_TO_JOIN_ASSEMBLED_UNIT", 
    "KICKED_SEARCH_ONLY_PLAYER", 
    "LEGIONARIES_FORBIDDEN", 
    "MODE_OFFLINE", 
    "NOT_IDLE", 
    "NOT_INVITED", 
    "NOT_IN_QUEUE", 
    "NOT_IN_SEARCH", 
    "NOT_READY", 
    "NO_ACCOUNT", 
    "NO_ARENA_VEHICLES", 
    "NO_AVAILABLE_SLOTS", 
    "NO_CLAN_MEMBERS", 
    "NO_PLAYER", 
    "NO_UNIT", 
    "NO_UNIT_ASSEMBLER", 
    "NO_UNIT_MGR", 
    "NO_VEHICLES", 
    "OFFLINE_PLAYER", 
    "OFF_SEASON", 
    "OK", 
    "PLAYER_IGNORED", 
    "PLAYER_READY", 
    "PREV_RATED_BATTLE_IN_PROGRESS", 
    "REMOVED_PLAYER", 
    "REMOVE_PLAYER_FAIL", 
    "RESTRICT_INVITED", 
    "RESTRICT_LEGIONARIES", 
    "SET_MEMBER_READY_FAIL", 
    "SLOT_NOT_CLOSED", 
    "SLOT_OCCUPIED", 
    "SLOT_RESERVED", 
    "SORTIES_FORBIDDEN", 
    "SPEC_BATTLE_END", 
    "TIMEOUT", 
    "TOO_FEW_POINTS", 
    "TOO_FEW_VEHICLES", 
    "TOO_FEW_VEHICLE_TYPE", 
    "TOO_MANY_CLOSED_SLOTS", 
    "TOO_MANY_LEGIONARIES", 
    "TOO_MANY_ROSTERS", 
    "TOO_MANY_VEHICLES", 
    "TOO_MANY_VEHICLE_TYPE", 
    "UNIT_ADD_FAIL", 
    "UNIT_ASSEMBLER_DISABLED", 
    "UNIT_ASSEMBLER_NO_DATE_RECEIVED", 
    "UNIT_ASSEMBLER_NO_MATCH_POSSIBLE", 
    "UNIT_ASSEMBLER_TIMEOUT", 
    "UNIT_ASSEMBLER_UNIT_NOT_SUPPORTED", 
    "UNIT_BACK_TO_QUEUE", 
    "UNIT_CHANGED_LEADER", 
    "UNIT_DESTROYED", 
    "UNIT_KICKED_FROM_QUEUE", 
    "UNIT_LOCKED_IN_QUEUE", 
    "UNIT_MGR_ENTITY_CREATION_FAIL", 
    "UNIT_NOT_IN_QUEUE", 
    "UNIT_RESTORED", 
    "VEHICLE_MISMATCH", 
    "VEHICLE_NOT_CHOSEN", 
    "WAITING_FOR_JOIN", 
    "WRONG_UNITMGR", 
    "WRONG_UNIT_API", 
    "WRONG_UNIT_REQUISITES", 
    "WRONG_VEHICLE"
  ], 
  "bases": []
}

### UnitBase.UNIT_FLAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "ARENA_FINISHED", 
    "CHANGED_STATE_ASQ", 
    "DEFAULT", 
    "DEV_MODE", 
    "EXTERNAL_LEGIONARIES_MATCHING", 
    "FINISH_ASSEMBLING", 
    "INVITE_ONLY", 
    "IN_ARENA", 
    "IN_PRE_ARENA", 
    "IN_QUEUE", 
    "IN_ROSTER_WAIT", 
    "IN_SEARCH", 
    "IS_DYNAMIC", 
    "IS_EXTERNAL_LOCK", 
    "KEEP_OFFLINE_ROSTER", 
    "LOCKED", 
    "MODAL_STATES", 
    "PRE_QUEUE", 
    "PRE_SEARCH", 
    "RATED_BATTLE_FORBIDDEN", 
    "SORTIES_FORBIDDEN"
  ], 
  "bases": []
}

### UnitBase.UNIT_MGR_FLAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "DEFAULT", 
    "EPIC", 
    "EVENT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "RTS", 
    "SPEC_BATTLE", 
    "SQUAD", 
    "STRONGHOLD", 
    "TOURNAMENT"
  ], 
  "bases": []
}

### UnitBase.UNIT_MGR_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "FINISH_ASSEMBLING_ACCOUNTS", 
    "IDLE", 
    "IN_AUTO_SEARCH", 
    "IN_PRE_ARENA", 
    "IN_QUEUE", 
    "REQUEUE_ASSEMBLER"
  ], 
  "bases": []
}

### UnitBase.UNIT_NOTIFY_CMD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "APPROVED_VEHICLE_LIST", 
    "AUTO_ASSEMBLED_MEMBER_ADDED", 
    "CHANGE_SQUAD_SIZE", 
    "EXTRAS_UPDATED", 
    "INCORRECT_EVENT_ENQUEUE_DATA", 
    "KICK_ALL", 
    "PLAYER_LIMITS_EXPIRED", 
    "PLAYER_ONLINE", 
    "PUBLISH_STATE_CHANGE", 
    "REMOVED_VEHICLE", 
    "REMOVED_VEHICLE_FROM_FILTER", 
    "REMOVED_VEHICLE_FROM_SQUAD", 
    "REMOVED_VEHICLE_MAX_SCOUT_EXCEED", 
    "REMOVED_VEHICLE_MAX_SPG_EXCEED", 
    "SET_MEMBER_READY", 
    "SET_VEHICLE_LIST", 
    "TRANSFER_LEADERSHIP", 
    "UPD_VEHICLE_DESCRS"
  ], 
  "bases": []
}

### UnitBase.UNIT_NOTIFY_ID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "PARENT_UNIT_MGR"
  ], 
  "bases": []
}

### UnitBase.UNIT_OP

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "ADD_PLAYER", 
    "ARENA_TYPE", 
    "CHANGE_ROLE", 
    "CLEAR_SEARCH_FLAGS", 
    "CLEAR_VEHICLE", 
    "CLOSE_SLOT", 
    "DEL_MEMBER", 
    "DEL_PLAYER_PROFILE", 
    "ESTIMATED_TIME_IN_QUEUE", 
    "EXTRAS_RESET", 
    "EXTRAS_UPDATE", 
    "GAMEPLAYS_MASK", 
    "GIVE_LEADERSHIP", 
    "MODAL_TIMESTAMP", 
    "OPEN_SLOT", 
    "READY_MASK", 
    "REMOVE_PLAYER", 
    "REMOVE_SEARCH_FLAGS", 
    "SET_COMMENT", 
    "SET_MEMBER", 
    "SET_PLAYER_PROFILE", 
    "SET_SEARCH_FLAGS", 
    "SET_SLOT", 
    "SET_VEHICLE", 
    "SET_VEHICLE_LIST", 
    "SQUAD_SIZE", 
    "UNIT_FLAGS", 
    "VEHICLE_DICT"
  ], 
  "bases": []
}

### UnitBase.UNIT_PUBLISHER_ERROR

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ALREADY_PUBLISHED", 
    "NOT_PUBLISHED", 
    "OK"
  ], 
  "bases": []
}

### UnitBase.UNIT_ROLE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "ADD_REMOVE_MEMBERS", 
    "AUTO_SEARCH", 
    "CAN_LEAD", 
    "CAN_USE_BOOST_EQUIPMENTS", 
    "CAN_USE_EXTRA_EQUIPMENTS", 
    "CHANGE_LEADERSHIP", 
    "CHANGE_ROSTER", 
    "COMMANDER_UPDATES", 
    "CREATOR", 
    "DEFAULT", 
    "INVITED", 
    "INVITE_KICK_PLAYERS", 
    "IN_ARENA", 
    "IN_AUTO_SEARCH", 
    "LEGIONARY", 
    "MANAGER", 
    "NON_IDLE", 
    "NO_LEGIONARY_CANDIDATES", 
    "OFFLINE", 
    "PRE_ARENA", 
    "SELF_ONLY", 
    "SELF_UNLOCKED", 
    "SOCIAL_ROLES", 
    "START_STOP_BATTLE"
  ], 
  "bases": []
}

### UnitBase.UNIT_SLOT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ANY", 
    "REMOVE"
  ], 
  "bases": []
}

### UnitBase.UnitAssemblerImplType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "EPIC", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "SQUAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### UnitBase.UnitAssemblerSearchFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "ALL_VEH_TIERS", 
    "DESTROY_UNIT_ON_ABORT", 
    "NO_FILTER", 
    "USE_VOICE", 
    "VEH_TIER_1", 
    "VEH_TIER_10", 
    "VEH_TIER_11", 
    "VEH_TIER_2", 
    "VEH_TIER_3", 
    "VEH_TIER_4", 
    "VEH_TIER_5", 
    "VEH_TIER_6", 
    "VEH_TIER_7", 
    "VEH_TIER_8", 
    "VEH_TIER_9"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### UnitBase.UnitBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 117, 
  "attribute_names": [
    "MAX_PLAYERS", 
    "_HEADER", 
    "_HEADER_SIZE", 
    "_IDS", 
    "_IDS_SIZE", 
    "_PLAYER_DATA", 
    "_PLAYER_DATA_SIZE", 
    "_PLAYER_SEARCH_FLAGS_TUPLE", 
    "_PLAYER_SEARCH_FLAGS_TUPLE_SIZE", 
    "_PLAYER_VEHICLES_LIST", 
    "_PLAYER_VEHICLES_LIST_SIZE", 
    "_PLAYER_VEHICLE_TUPLE", 
    "_PLAYER_VEHICLE_TUPLE_SIZE", 
    "_SLOT_PLAYERS", 
    "_SLOT_PLAYERS_SIZE", 
    "_UnitBase__packPlayerData", 
    "_UnitBase__packPlayerExtraData", 
    "_UnitBase__packProfileVehicle", 
    "_UnitBase__unpackPlayerData", 
    "_UnitBase__unpackPlayerExtraData", 
    "_UnitBase__unpackProfileVehicle", 
    "_UnitBase__updateReadyMask", 
    "_VEHICLE_DICT_HEADER", 
    "_VEHICLE_DICT_HEADER_SIZE", 
    "_VEHICLE_DICT_ITEM", 
    "_VEHICLE_DICT_ITEM_SIZE", 
    "_VEHICLE_PROFILE_HEADER", 
    "_VEHICLE_PROFILE_HEADER_SIZE", 
    "_addPlayer", 
    "_appendCmdrOp", 
    "_autoSelectProfileVehicle", 
    "_canUseVehicles", 
    "_changePlayerRole", 
    "_checkAllVehiclesMatchSlot", 
    "_clearVehicle", 
    "_closeSlot", 
    "_delMemberBySlot", 
    "_delProfileVehicle", 
    "_extrasHandler", 
    "_getLeaderDBID", 
    "_giveLeadership", 
    "_initClean", 
    "_initExtrasHandler", 
    "_isValidMember", 
    "_makePlayerExtraDataForClient", 
    "_openSlot", 
    "_opsFormatDefs", 
    "_packFullVehDictUpdates", 
    "_packVehicleDict", 
    "_refreshFreeSlots", 
    "_removePlayer", 
    "_reserveUnitSlot", 
    "_setArenaType", 
    "_setEstimatedTimeInQueue", 
    "_setGameplaysMask", 
    "_setMember", 
    "_setModalTimestamp", 
    "_setProfileVehicle", 
    "_setProfileVehicleByData", 
    "_setReadyMask", 
    "_setRosterSlot", 
    "_setSquadSize", 
    "_setUnitFlags", 
    "_setVehicle", 
    "_setVehicleList", 
    "_storeNotification", 
    "_unpackPlayer", 
    "_unpackRosterSlot", 
    "_unpackVehicleDict", 
    "anyReady", 
    "checkVehicleLevelsRange", 
    "checkVehicleTypesRange", 
    "clearAutoSearchFlags", 
    "dump", 
    "getAccountsStates", 
    "getAutoSearchFlags", 
    "getAutoSearchFlagsOfAccount", 
    "getClosedSlotsCount", 
    "getCommanderDBID", 
    "getLegionaryCount", 
    "getLegionaryMaxCount", 
    "getMaxSlotCount", 
    "getPacked", 
    "getPointsSum", 
    "getRosterType", 
    "getSquadSize", 
    "hasAutoSearchFlags", 
    "hasInArenaMembers", 
    "isDevMode", 
    "isDirty", 
    "isDynamic", 
    "isEmpty", 
    "isFinishAssembling", 
    "isIdle", 
    "isInArena", 
    "isInQueue", 
    "isInSearch", 
    "isInviteOnly", 
    "isLocked", 
    "isMemberReady", 
    "isMultiVehicle", 
    "isReady", 
    "isSortiesForbidden", 
    "isSquad", 
    "pack", 
    "removeAutoSearchFlags", 
    "resetExtras", 
    "setAutoSearchFlags", 
    "setComment", 
    "setMemberReady", 
    "shouldPublish", 
    "unpack", 
    "updateUnitExtras"
  ], 
  "bases": [
    "ops_pack.OpsUnpacker"
  ]
}

### UnitBase.UnitBase._UnitBase__packPlayerData

- Kind: method
- Signature: (self, accountDBID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase._UnitBase__packPlayerExtraData

- Kind: method
- Signature: (packedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase._UnitBase__packProfileVehicle

- Kind: method
- Signature: (self, accountDBID, profileVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase._UnitBase__unpackPlayerData

- Kind: method
- Signature: (self, packedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase._UnitBase__unpackPlayerExtraData

- Kind: method
- Signature: (packedData, initialOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase._UnitBase__unpackProfileVehicle

- Kind: method
- Signature: (self, packedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase._UnitBase__updateReadyMask

- Kind: method
- Signature: (self, accountDBID, newSlotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase._addPlayer

- Kind: method
- Signature: (self, accountDBID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase._appendCmdrOp

- Kind: method
- Signature: (self, op, packedArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase._autoSelectProfileVehicle

- Kind: method
- Signature: (self, accountDBID, unitVehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase._canUseVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase._changePlayerRole

- Kind: method
- Signature: (self, accountDBID, roleFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase._checkAllVehiclesMatchSlot

- Kind: method
- Signature: (self, accountDBID, unitSlotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase._clearVehicle

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase._closeSlot

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase._delMemberBySlot

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase._delProfileVehicle

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase._extrasHandler

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase._getLeaderDBID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase._giveLeadership

- Kind: method
- Signature: (self, newLeaderDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase._initClean

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase._initExtrasHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase._isValidMember

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase._makePlayerExtraDataForClient

- Kind: method
- Signature: (self, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase._openSlot

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase._packFullVehDictUpdates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase._packVehicleDict

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase._refreshFreeSlots

- Kind: method
- Signature: (self, prevMax, newMax)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase._removePlayer

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase._reserveUnitSlot

- Kind: method
- Signature: (self, unitSlotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase._setArenaType

- Kind: method
- Signature: (self, newArenaType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase._setEstimatedTimeInQueue

- Kind: method
- Signature: (self, estimatedTimeInQueue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase._setGameplaysMask

- Kind: method
- Signature: (self, newGameplaysMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase._setMember

- Kind: method
- Signature: (self, accountDBID, slotChosenIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase._setModalTimestamp

- Kind: method
- Signature: (self, timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase._setProfileVehicle

- Kind: method
- Signature: (self, accountDBID, vehCompDescr, vehOutfitCD, seasonType, marksOnGun, prestigeLevel, stFrags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase._setProfileVehicleByData

- Kind: method
- Signature: (self, packedOps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase._setReadyMask

- Kind: method
- Signature: (self, mask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase._setRosterSlot

- Kind: method
- Signature: (self, rosterSlotIdx, packedSlot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase._setSquadSize

- Kind: method
- Signature: (self, newSquadSize)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase._setUnitFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase._setVehicle

- Kind: method
- Signature: (self, accountDBID, vehTypeCompDescr, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase._setVehicleList

- Kind: method
- Signature: (self, accountDBID, vehShortList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase._storeNotification

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase._unpackPlayer

- Kind: method
- Signature: (self, packedOps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase._unpackRosterSlot

- Kind: method
- Signature: (self, packedOps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase._unpackVehicleDict

- Kind: method
- Signature: (self, packedOps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase.anyReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase.checkVehicleLevelsRange

- Kind: method
- Signature: (self, lvlsByClass, commonLvls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase.checkVehicleTypesRange

- Kind: method
- Signature: (self, vehicleTypes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase.clearAutoSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase.dump

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase.getAccountsStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase.getAutoSearchFlags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase.getAutoSearchFlagsOfAccount

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase.getClosedSlotsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase.getCommanderDBID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase.getLegionaryCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase.getLegionaryMaxCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase.getMaxSlotCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase.getPacked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase.getPointsSum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase.getRosterType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase.getSquadSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase.hasAutoSearchFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase.hasInArenaMembers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase.isDevMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase.isDirty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase.isDynamic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase.isFinishAssembling

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase.isIdle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase.isInArena

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase.isInQueue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase.isInSearch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase.isInviteOnly

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase.isLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase.isMemberReady

- Kind: method
- Signature: (self, accountDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase.isMultiVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase.isReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase.isSortiesForbidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase.isSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase.removeAutoSearchFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase.resetExtras

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase.setAutoSearchFlags

- Kind: method
- Signature: (self, accountDBID, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase.setComment

- Kind: method
- Signature: (self, strComment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase.setMemberReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase.shouldPublish

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase.unpack

- Kind: method
- Signature: (self, packed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitBase.updateUnitExtras

- Kind: method
- Signature: (self, updateStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitBase"
}

### UnitBase.UnitPlayerDataKey

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "ACCOUNT", 
    "ACCOUNT_ID", 
    "ACCOUNT_NEW_WTR", 
    "ACCOUNT_WTR", 
    "BADGES", 
    "BATTLES_COUNT", 
    "CLAN_ABBREV", 
    "CLAN_DBID", 
    "CLAN_NAME", 
    "CLAN_ROLE", 
    "EXTRA_DATA", 
    "HAS_WINBACK_TOKEN", 
    "IGRTYPE", 
    "IS_PREMIUM", 
    "MAP_BLACKLIST", 
    "MATCHMAKER_STATS", 
    "NICKNAME", 
    "OFFLINE", 
    "PERIPHERY_ID", 
    "RATING", 
    "ROLE", 
    "TIME_JOIN", 
    "VEH_BATTLES_COUNT", 
    "VEH_DICT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### UnitBase.UnitRoster

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "DEFAULT_SLOT_PACK", 
    "LIMITS_TYPE", 
    "MAX_CLOSED_SLOTS", 
    "MAX_SLOTS", 
    "MAX_UNIT_ASSEMBLER_ARTY", 
    "MAX_UNIT_POINTS_SUM", 
    "MIN_UNIT_POINTS_SUM", 
    "SLOT_TYPE"
  ], 
  "bases": [
    "UnitRoster.BaseUnitRoster"
  ]
}

### UnitBase.UnitVehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

UnitVehicle(vehInvID, vehTypeCompDescr, vehLevel, vehClassIdx)

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "vehClassIdx", 
    "vehInvID", 
    "vehLevel", 
    "vehTypeCompDescr"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### UnitBase.UnitVehicle._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "UnitBase.UnitVehicle"
}

### UnitBase.UnitVehicle._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new UnitVehicle object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "UnitBase.UnitVehicle"
}

### UnitBase.UnitVehicle._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new UnitVehicle object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "UnitBase.UnitVehicle"
}

### UnitBase.UnitVehicle.vehClassIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "UnitBase.UnitVehicle"
}

### UnitBase.UnitVehicle.vehInvID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "UnitBase.UnitVehicle"
}

### UnitBase.UnitVehicle.vehLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "UnitBase.UnitVehicle"
}

### UnitBase.UnitVehicle.vehTypeCompDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "UnitBase.UnitVehicle"
}

### UnitBase.VEHICLE_CLASS_SPG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### UnitBase._BAD_CLASS_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### UnitBase._entityNameFromFlags

- Kind: function
- Signature: (flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### UnitBase._invitationTypeFromFlags

- Kind: function
- Signature: (flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### UnitBase._prebattleTypeFromFlags

- Kind: function
- Signature: (flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### UnitBase._tagsFromFlags

- Kind: function
- Signature: (flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### UnitBase._unitAssemblerTypeFromFlags

- Kind: function
- Signature: (flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### UnitBase.buildNamesDict

- Kind: function
- Signature: (constDefClass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### UnitBase.extendTiersFilter

- Kind: function
- Signature: (filterFlags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### UnitBase.initOpsFormatDef

- Kind: function
- Signature: (opsFormatDefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### UnitBase.listvalues

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### UnitBase.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### UnitBase.packPascalString

- Kind: function
- Signature: (s)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### UnitBase.reprBitMaskFromDict

- Kind: function
- Signature: (bitMask, nameDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### UnitBase.unpackPascalString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### UnitBase.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### UnitBase.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### UnitBase.xrange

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

- UnitBase.BadgesCommon — DECLARES_METHOD → UnitBase.BadgesCommon._getBadgeIDsFormat (Runtime class dictionary)
- UnitBase.BadgesCommon — DECLARES_METHOD → UnitBase.BadgesCommon._packLen (Runtime class dictionary)
- UnitBase.BadgesCommon — DECLARES_METHOD → UnitBase.BadgesCommon._unpackLen (Runtime class dictionary)
- UnitBase.BadgesCommon — DECLARES_METHOD → UnitBase.BadgesCommon.getExtraInfo (Runtime class dictionary)
- UnitBase.BadgesCommon — DECLARES_METHOD → UnitBase.BadgesCommon.packPlayerBadges (Runtime class dictionary)
- UnitBase.BadgesCommon — DECLARES_METHOD → UnitBase.BadgesCommon.selectedBadgesEmpty (Runtime class dictionary)
- UnitBase.BadgesCommon — DECLARES_METHOD → UnitBase.BadgesCommon.unpackPlayerBadges (Runtime class dictionary)
- UnitBase.BadgesCommon — INHERITS → __builtin__.object (Runtime class __bases__)
- UnitBase.BaseUnitRosterSlot — DECLARES_METHOD → UnitBase.BaseUnitRosterSlot.checkVehicle (Runtime class dictionary)
- UnitBase.BaseUnitRosterSlot — DECLARES_METHOD → UnitBase.BaseUnitRosterSlot.getPackSize (Runtime class dictionary)
- UnitBase.BaseUnitRosterSlot — DECLARES_METHOD → UnitBase.BaseUnitRosterSlot.isNationMaskFull (Runtime class dictionary)
- UnitBase.BaseUnitRosterSlot — DECLARES_METHOD → UnitBase.BaseUnitRosterSlot.isVehClassMaskFull (Runtime class dictionary)
- UnitBase.BaseUnitRosterSlot — DECLARES_METHOD → UnitBase.BaseUnitRosterSlot.pack (Runtime class dictionary)
- UnitBase.BaseUnitRosterSlot — DECLARES_METHOD → UnitBase.BaseUnitRosterSlot.unpack (Runtime class dictionary)
- UnitBase.BaseUnitRosterSlot — INHERITS → __builtin__.object (Runtime class __bases__)
- UnitBase.BattleRoyaleRoster — INHERITS → UnitRoster.BaseUnitRoster (Runtime class __bases__)
- UnitBase.BitfieldHelper — DECLARES_METHOD → UnitBase.BitfieldHelper.bitToFlag (Runtime class dictionary)
- UnitBase.BitfieldHelper — DECLARES_METHOD → UnitBase.BitfieldHelper.compare (Runtime class dictionary)
- UnitBase.BitfieldHelper — DECLARES_METHOD → UnitBase.BitfieldHelper.isSetBit (Runtime class dictionary)
- UnitBase.BitfieldHelper — DECLARES_METHOD → UnitBase.BitfieldHelper.isSetFlag (Runtime class dictionary)
- UnitBase.BitfieldHelper — DECLARES_METHOD → UnitBase.BitfieldHelper.setBit (Runtime class dictionary)
- UnitBase.BitfieldHelper — DECLARES_METHOD → UnitBase.BitfieldHelper.setFlag (Runtime class dictionary)
- UnitBase.BitfieldHelper — DECLARES_METHOD → UnitBase.BitfieldHelper.toggleBit (Runtime class dictionary)
- UnitBase.BitfieldHelper — DECLARES_METHOD → UnitBase.BitfieldHelper.toggleFlag (Runtime class dictionary)
- UnitBase.BitfieldHelper — DECLARES_METHOD → UnitBase.BitfieldHelper.unsetBit (Runtime class dictionary)
- UnitBase.BitfieldHelper — DECLARES_METHOD → UnitBase.BitfieldHelper.unsetFlag (Runtime class dictionary)
- UnitBase.BitfieldHelper — DECLARES_PROPERTY → UnitBase.BitfieldHelper.value (Runtime property descriptor)
- UnitBase.ClanBattleExtrasHandler — DECLARES_METHOD → UnitBase.ClanBattleExtrasHandler.new (Runtime class dictionary)
- UnitBase.ClanBattleExtrasHandler — DECLARES_METHOD → UnitBase.ClanBattleExtrasHandler.updateUnitExtras (Runtime class dictionary)
- UnitBase.ClanBattleExtrasHandler — INHERITS → unit_helpers.ExtrasHandler.SimpleExtrasHandler (Runtime class __bases__)
- UnitBase.EmptyExtrasHandler — DECLARES_METHOD → UnitBase.EmptyExtrasHandler.new (Runtime class dictionary)
- UnitBase.EmptyExtrasHandler — DECLARES_METHOD → UnitBase.EmptyExtrasHandler.pack (Runtime class dictionary)
- UnitBase.EmptyExtrasHandler — DECLARES_METHOD → UnitBase.EmptyExtrasHandler.reset (Runtime class dictionary)
- UnitBase.EmptyExtrasHandler — DECLARES_METHOD → UnitBase.EmptyExtrasHandler.unpack (Runtime class dictionary)
- UnitBase.EmptyExtrasHandler — DECLARES_METHOD → UnitBase.EmptyExtrasHandler.updateUnitExtras (Runtime class dictionary)
- UnitBase.EmptyExtrasHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- UnitBase.EpicRoster — INHERITS → UnitRoster.BaseUnitRoster (Runtime class __bases__)
- UnitBase.EventRoster — INHERITS → UnitRoster.BaseUnitRoster (Runtime class __bases__)
- UnitBase.ExternalExtrasHandler — DECLARES_METHOD → UnitBase.ExternalExtrasHandler.new (Runtime class dictionary)
- UnitBase.ExternalExtrasHandler — INHERITS → unit_helpers.ExtrasHandler.SimpleExtrasHandler (Runtime class __bases__)
- UnitBase.INVITATION_TYPE — DECLARES_METHOD → UnitBase.INVITATION_TYPE.invitationTypeFromArenaBonusType (Runtime class dictionary)
- UnitBase.MapBoxRoster — INHERITS → UnitRoster.BaseUnitRoster (Runtime class __bases__)
- UnitBase.OpsUnpacker — DECLARES_METHOD → UnitBase.OpsUnpacker._appendOp (Runtime class dictionary)
- UnitBase.OpsUnpacker — DECLARES_METHOD → UnitBase.OpsUnpacker._onUnpackedOp (Runtime class dictionary)
- UnitBase.OpsUnpacker — DECLARES_METHOD → UnitBase.OpsUnpacker.storeOp (Runtime class dictionary)
- UnitBase.OpsUnpacker — DECLARES_METHOD → UnitBase.OpsUnpacker.unpackOps (Runtime class dictionary)
- UnitBase.ProfileVehicle — DECLARES_METHOD → UnitBase.ProfileVehicle._asdict (Runtime class dictionary)
- UnitBase.ProfileVehicle — DECLARES_METHOD → UnitBase.ProfileVehicle._make (Runtime class dictionary)
- UnitBase.ProfileVehicle — DECLARES_METHOD → UnitBase.ProfileVehicle._replace (Runtime class dictionary)
- UnitBase.ProfileVehicle — DECLARES_PROPERTY → UnitBase.ProfileVehicle.marksOnGun (Runtime property descriptor)
- UnitBase.ProfileVehicle — DECLARES_PROPERTY → UnitBase.ProfileVehicle.prestigeLevel (Runtime property descriptor)
- UnitBase.ProfileVehicle — DECLARES_PROPERTY → UnitBase.ProfileVehicle.seasonType (Runtime property descriptor)
- UnitBase.ProfileVehicle — DECLARES_PROPERTY → UnitBase.ProfileVehicle.stFrags (Runtime property descriptor)
- UnitBase.ProfileVehicle — DECLARES_PROPERTY → UnitBase.ProfileVehicle.vehCompDescr (Runtime property descriptor)
- UnitBase.ProfileVehicle — DECLARES_PROPERTY → UnitBase.ProfileVehicle.vehOutfitCD (Runtime property descriptor)
- UnitBase.ProfileVehicle — INHERITS → __builtin__.tuple (Runtime class __bases__)
- UnitBase.SpecRoster — INHERITS → UnitRoster.BaseUnitRoster (Runtime class __bases__)
- UnitBase.SquadExtrasHandler — INHERITS → unit_helpers.ExtrasHandler.SimpleExtrasHandler (Runtime class __bases__)
- UnitBase.SquadRoster — INHERITS → UnitRoster.BaseUnitRoster (Runtime class __bases__)
- UnitBase.UnitAssemblerImplType — INHERITS → __builtin__.object (Runtime class __bases__)
- UnitBase.UnitAssemblerSearchFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase._UnitBase__packPlayerData (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase._UnitBase__packPlayerExtraData (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase._UnitBase__packProfileVehicle (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase._UnitBase__unpackPlayerData (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase._UnitBase__unpackPlayerExtraData (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase._UnitBase__unpackProfileVehicle (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase._UnitBase__updateReadyMask (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase._addPlayer (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase._appendCmdrOp (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase._autoSelectProfileVehicle (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase._canUseVehicles (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase._changePlayerRole (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase._checkAllVehiclesMatchSlot (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase._clearVehicle (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase._closeSlot (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase._delMemberBySlot (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase._delProfileVehicle (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase._getLeaderDBID (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase._giveLeadership (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase._initClean (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase._initExtrasHandler (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase._isValidMember (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase._makePlayerExtraDataForClient (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase._openSlot (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase._packFullVehDictUpdates (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase._packVehicleDict (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase._refreshFreeSlots (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase._removePlayer (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase._reserveUnitSlot (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase._setArenaType (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase._setEstimatedTimeInQueue (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase._setGameplaysMask (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase._setMember (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase._setModalTimestamp (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase._setProfileVehicle (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase._setProfileVehicleByData (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase._setReadyMask (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase._setRosterSlot (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase._setSquadSize (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase._setUnitFlags (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase._setVehicle (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase._setVehicleList (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase._storeNotification (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase._unpackPlayer (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase._unpackRosterSlot (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase._unpackVehicleDict (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase.anyReady (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase.checkVehicleLevelsRange (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase.checkVehicleTypesRange (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase.clearAutoSearchFlags (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase.dump (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase.getAccountsStates (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase.getAutoSearchFlags (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase.getAutoSearchFlagsOfAccount (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase.getClosedSlotsCount (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase.getCommanderDBID (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase.getLegionaryCount (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase.getLegionaryMaxCount (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase.getMaxSlotCount (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase.getPacked (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase.getPointsSum (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase.getRosterType (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase.getSquadSize (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase.hasAutoSearchFlags (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase.hasInArenaMembers (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase.isDevMode (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase.isDirty (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase.isDynamic (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase.isEmpty (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase.isFinishAssembling (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase.isIdle (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase.isInArena (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase.isInQueue (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase.isInSearch (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase.isInviteOnly (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase.isLocked (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase.isMemberReady (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase.isMultiVehicle (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase.isReady (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase.isSortiesForbidden (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase.isSquad (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase.pack (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase.removeAutoSearchFlags (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase.resetExtras (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase.setAutoSearchFlags (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase.setComment (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase.setMemberReady (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase.shouldPublish (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase.unpack (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_METHOD → UnitBase.UnitBase.updateUnitExtras (Runtime class dictionary)
- UnitBase.UnitBase — DECLARES_PROPERTY → UnitBase.UnitBase._extrasHandler (Runtime property descriptor)
- UnitBase.UnitBase — INHERITS → ops_pack.OpsUnpacker (Runtime class __bases__)
- UnitBase.UnitPlayerDataKey — INHERITS → __builtin__.object (Runtime class __bases__)
- UnitBase.UnitRoster — INHERITS → UnitRoster.BaseUnitRoster (Runtime class __bases__)
- UnitBase.UnitVehicle — DECLARES_METHOD → UnitBase.UnitVehicle._asdict (Runtime class dictionary)
- UnitBase.UnitVehicle — DECLARES_METHOD → UnitBase.UnitVehicle._make (Runtime class dictionary)
- UnitBase.UnitVehicle — DECLARES_METHOD → UnitBase.UnitVehicle._replace (Runtime class dictionary)
- UnitBase.UnitVehicle — DECLARES_PROPERTY → UnitBase.UnitVehicle.vehClassIdx (Runtime property descriptor)
- UnitBase.UnitVehicle — DECLARES_PROPERTY → UnitBase.UnitVehicle.vehInvID (Runtime property descriptor)
- UnitBase.UnitVehicle — DECLARES_PROPERTY → UnitBase.UnitVehicle.vehLevel (Runtime property descriptor)
- UnitBase.UnitVehicle — DECLARES_PROPERTY → UnitBase.UnitVehicle.vehTypeCompDescr (Runtime property descriptor)
- UnitBase.UnitVehicle — INHERITS → __builtin__.tuple (Runtime class __bases__)
- UnitBase.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- UnitBase — IMPORTS → copy (Runtime module namespace reference)
- UnitBase — IMPORTS → future.moves.pickle (Runtime module namespace reference)
- UnitBase — IMPORTS → items.vehicles (Runtime module namespace reference)
- UnitBase — IMPORTS → struct (Runtime module namespace reference)
- UnitBase — IMPORTS → typing (Runtime module namespace reference)
- UnitBase — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:17Z | runtime_introspection | Read-only REPL inventory: 214 symbols and 170 relationships.
