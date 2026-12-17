# items.tankmen runtime API

- Module: items.tankmen
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:58:38Z
- Symbols: 221
- Resources: 0

## Runtime symbols

### items.tankmen

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 156, 
  "attribute_names": [
    "ACTIVE_NOT_GROUP_SKILLS", 
    "ALL_SKILLS_MASK", 
    "Any", 
    "COMMANDER_ADDITION_RATIO", 
    "COMMON_SKILLS", 
    "COMMON_SKILLS_ORDERED", 
    "COMMON_SKILL_ROLE_TYPE", 
    "Cache", 
    "CrewBooksCache", 
    "CrewSkinsCache", 
    "Dict", 
    "EXTENDED_VEHICLE_TYPE_ID_FLAG", 
    "ITEM_DEFS_PATH", 
    "ITEM_TYPES", 
    "LEARNABLE_ACTIVE_SKILLS", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG_DEV", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "List", 
    "MAX_FREE_SKILLS_SIZE", 
    "MAX_SKILLS_EFFICIENCY", 
    "MAX_SKILLS_EFFICIENCY_XP", 
    "MAX_SKILLS_IN_RECRUIT_TOKEN", 
    "MAX_SKILL_LEVEL", 
    "MAX_XP_REUSE_FRACTION", 
    "MIN_ROLE_LEVEL", 
    "MIN_XP_REUSE_FRACTION", 
    "NO_SKILL", 
    "NO_SLOT", 
    "NPS", 
    "OperationsRestrictions", 
    "Optional", 
    "PassportCache", 
    "RECRUIT_TMAN_TOKEN_PREFIX", 
    "RECRUIT_TMAN_TOKEN_TOTAL_PARTS", 
    "ROLES", 
    "ROLES_AND_COMMON_SKILLS", 
    "ROLES_BY_SKILLS", 
    "SKILLS_BY_ROLES", 
    "SKILLS_BY_ROLES_ORDERED", 
    "SKILL_INDICES", 
    "SKILL_LEVELS_PER_RANK", 
    "SKILL_NAMES", 
    "Sequence", 
    "Set", 
    "SkillUtilization", 
    "SoftException", 
    "TYPE_CHECKING", 
    "TankmanDescr", 
    "TankmanFlags", 
    "Tuple", 
    "UNLEARNABLE_SKILLS", 
    "VEHICLE_CLASS_TAGS", 
    "VEHICLE_NO_CREW_TRANSFER_PENALTY_TAG", 
    "VEHICLE_WOT_PLUS_TAG", 
    "_CREW_BOOKS_XML_PATH", 
    "_CREW_SKINS_XML_PATH", 
    "_LEVELUP_K1", 
    "_LEVELUP_K2", 
    "_MAX_FREE_XP", 
    "_createNationsConfig", 
    "_g_crewSkinsConfig", 
    "_g_levelXpCosts", 
    "_g_nationsConfig", 
    "_g_skillXpCosts", 
    "_g_skillsConfig", 
    "_g_tankmenGroupNames", 
    "_g_totalFirstSkillXpCost", 
    "_getItemByCompactDescr", 
    "_makeLevelXpCosts", 
    "_makeSkillXpCosts", 
    "absolute_import", 
    "acceptOn", 
    "bisectLE", 
    "chain", 
    "crewMemberPreviewProducer", 
    "crew_books_constants", 
    "crew_skins_constants", 
    "defaultdict", 
    "distinctFrom", 
    "division", 
    "findBestGroupByGroupIDs", 
    "findGroupsByIDs", 
    "fixObsoleteNames", 
    "g_cache", 
    "generateCompactDescr", 
    "generatePassport", 
    "generateRecruitToken", 
    "generateSkills", 
    "generateTankmen", 
    "getCommanderGroup", 
    "getCommanderInfo", 
    "getCommanderSkinID", 
    "getCrewGroups", 
    "getGroupTags", 
    "getItemByCompactDescr", 
    "getLessMasteredIDX", 
    "getNationConfig", 
    "getNationGroups", 
    "getNextUniqueID", 
    "getNextUniqueIDs", 
    "getRecruitInfoFromToken", 
    "getSkillRoleType", 
    "getSkillsConfig", 
    "getSkillsMask", 
    "getSpecialVoiceTag", 
    "getTankmanDeviceNameByIdxInCrew", 
    "getTankmanGroup", 
    "getTankmenGroupNames", 
    "getTankmenWithTag", 
    "getTokenFromRecruitInfo", 
    "hasTagInTankmenGroup", 
    "init", 
    "isItemWithCompactDescrExist", 
    "isRestorable", 
    "iterAffectedRolesByEquipment", 
    "makeTmanDescrByTmanData", 
    "map", 
    "math", 
    "maxAttempts", 
    "nations", 
    "ownVehicleHasTags", 
    "packByte", 
    "parseIntCompactDescr", 
    "parseNationSpecAndRole", 
    "partial", 
    "passportProducer", 
    "passport_generator", 
    "pdc", 
    "presetSkillsFromCfg", 
    "random", 
    "readCrewBooksCacheFromXML", 
    "readCrewSkinsCacheFromXML", 
    "round_py2_style_int", 
    "s", 
    "skills_components", 
    "skills_constants", 
    "skills_readers", 
    "sortTankmanRoles", 
    "stripNonBattle", 
    "struct", 
    "tankmenGroupCanChangeRole", 
    "tankmenGroupHasRole", 
    "tankmen_cfg", 
    "tankmen_components", 
    "tankmen_readers", 
    "unpackByte", 
    "unpackCrewParams", 
    "validateCrewToLearnCrewBook", 
    "vehicles", 
    "viewitems", 
    "viewvalues", 
    "x", 
    "xrange", 
    "zip"
  ]
}

### items.tankmen.COMMANDER_ADDITION_RATIO

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.tankmen.COMMON_SKILL_ROLE_TYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.tankmen.Cache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_Cache__crewBooks", 
    "_Cache__crewSkins", 
    "crewBooks", 
    "crewSkins", 
    "initCrewBooks", 
    "initCrewSkins"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.tankmen.Cache.crewBooks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.Cache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 2696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.Cache.crewSkins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.Cache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 2688, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.Cache.initCrewBooks

- Kind: method
- Signature: (self, pricesCache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.Cache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pricesCache"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 2676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.Cache.initCrewSkins

- Kind: method
- Signature: (self, pricesCache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.Cache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "pricesCache"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 2664, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.CrewBooksCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "books", 
    "getCrewBookExp", 
    "itemToPriceGroup", 
    "priceGroupNames", 
    "priceGroupTags", 
    "priceGroups", 
    "rarityGroups", 
    "validateBookPersonality", 
    "validateCrewBookNation"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.tankmen.CrewBooksCache.getCrewBookExp

- Kind: method
- Signature: (self, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.CrewBooksCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "id"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/crew_books_components.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.CrewBooksCache.validateBookPersonality

- Kind: method
- Signature: (self, itemId, tmanInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.CrewBooksCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemId", 
      "tmanInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/crew_books_components.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.CrewBooksCache.validateCrewBookNation

- Kind: method
- Signature: (self, itemId, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.CrewBooksCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemId", 
      "nationID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/crew_books_components.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.CrewSkinsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_validateItem", 
    "itemToPriceGroup", 
    "priceGroupNames", 
    "priceGroupTags", 
    "priceGroups", 
    "skins", 
    "validateCrewSkin"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.tankmen.CrewSkinsCache._validateItem

- Kind: method
- Signature: (tmanDescr, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.CrewSkinsCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "tmanDescr", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/crew_skins_components.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.CrewSkinsCache.validateCrewSkin

- Kind: method
- Signature: (self, tmanDescr, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.CrewSkinsCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tmanDescr", 
      "itemId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/crew_skins_components.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.Dict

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

### items.tankmen.EXTENDED_VEHICLE_TYPE_ID_FLAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.tankmen.ITEM_DEFS_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.tankmen.ITEM_TYPES

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "shell", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "pet", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleChassis", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "optionalDevice", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleRadio", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "customizationItem", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleEngine", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "equipment", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleTurret", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleGun", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleFuelTank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewBook", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tankman", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewSkin", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.ITEM_TYPES"
}

### items.tankmen.LOG_CURRENT_EXCEPTION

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

### items.tankmen.LOG_DEBUG_DEV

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

### items.tankmen.LOG_ERROR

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

### items.tankmen.LOG_WARNING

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

### items.tankmen.List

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
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### items.tankmen.MAX_FREE_SKILLS_SIZE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.tankmen.MAX_SKILLS_EFFICIENCY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### items.tankmen.MAX_SKILLS_EFFICIENCY_XP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.tankmen.MAX_SKILLS_IN_RECRUIT_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.int"
}

### items.tankmen.MAX_SKILL_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.tankmen.MAX_XP_REUSE_FRACTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### items.tankmen.MIN_ROLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.tankmen.MIN_XP_REUSE_FRACTION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### items.tankmen.NO_SKILL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.tankmen.NO_SLOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.tankmen.NPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BONUS_SKILL_ENABLING_FREQUENCY", 
    "MAX_BONUS_SKILLS_PER_ROLE", 
    "MAX_MAJOR_PERKS"
  ], 
  "bases": []
}

### items.tankmen.OperationsRestrictions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_OperationsRestrictions__groupTags", 
    "isPassportReplacementForbidden"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.tankmen.OperationsRestrictions.isPassportReplacementForbidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.OperationsRestrictions", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.PassportCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.list"
  ]
}

### items.tankmen.RECRUIT_TMAN_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### items.tankmen.RECRUIT_TMAN_TOKEN_TOTAL_PARTS

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.int"
}

### items.tankmen.SKILL_LEVELS_PER_RANK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.tankmen.Sequence

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Sequence", 
    "_abcoll.Sized", 
    "typing.Iterable", 
    "typing.Container"
  ]
}

### items.tankmen.Set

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
    "__builtin__.set", 
    "typing.MutableSet"
  ]
}

### items.tankmen.SkillUtilization

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BONUS_SKILL", 
    "FREE_SKILL", 
    "MAJOR_SKILL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.tankmen.SoftException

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

### items.tankmen.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.tankmen.TankmanDescr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 88, 
  "attribute_names": [
    "_TankmanDescr__findAffordableLevel", 
    "_TankmanDescr__initBonusSkillLevels", 
    "_TankmanDescr__initFromCompactDescr", 
    "_TankmanDescr__levelUpLastSkill", 
    "_TankmanDescr__paramsOnVehicle", 
    "_TankmanDescr__readSkills", 
    "_updateRank", 
    "addSkill", 
    "addXP", 
    "bonusSkills", 
    "bonusSkillsLevels", 
    "checkCrewRestrictionsByVehicleTags", 
    "checkRestrictionsByVehicleTags", 
    "checkSkillsRestrictionsByVehicleTags", 
    "dropIrrelevantSkills", 
    "dropSkill", 
    "dropSkills", 
    "earnedSkills", 
    "earnedSkillsCount", 
    "freeSkills", 
    "freeXP", 
    "getActiveBonusSkills", 
    "getActiveSkills", 
    "getActiveSkillsMask", 
    "getBattleXpGainFactor", 
    "getBonusSkillsForRole", 
    "getFullSkillsCount", 
    "getNewBonusSkillsCount", 
    "getNewSkillsCount", 
    "getPassport", 
    "getPossibleBonusSkills", 
    "getResidualXpForNextSkillLevel", 
    "getRestrictions", 
    "getRoleBonusSkills", 
    "getSkillLevelFromXp", 
    "getSkillsCountFromXp", 
    "getSkillsMask", 
    "getTotalSkillsProgress", 
    "getTotalSkillsProgressPercent", 
    "getXpCostForSkillsLevels", 
    "gid", 
    "group", 
    "hasMaxEfficiency", 
    "hasSkills", 
    "irrelevantSkills", 
    "isFreeDropSkills", 
    "isFreeSkillCompletionRequiped", 
    "isMaxSkillXp", 
    "isMaxedXp", 
    "isOwnVehicleOrPremium", 
    "isRestorable", 
    "isUnique", 
    "kpi", 
    "lastSkillLevel", 
    "lastSkillNumber", 
    "lastSkillSeqNumber", 
    "levelUpXpCost", 
    "makeCompactDescr", 
    "maxSkillsCount", 
    "nativeRoles", 
    "needEfficiencyXP", 
    "needXpForMaxSkills", 
    "needXpForVeteran", 
    "newFreeSkillsCount", 
    "replaceFreeSkill", 
    "replacePassport", 
    "respecialize", 
    "roleID", 
    "roleLevel", 
    "selectedBonusSkillsCount", 
    "selectedFreeSkills", 
    "selectedFreeSkillsCount", 
    "selectedSkills", 
    "selectedSkillsCount", 
    "skillLevel", 
    "skillLevels", 
    "skillUpXpCost", 
    "skills", 
    "skillsEfficiency", 
    "totalBonusSkills", 
    "totalMajorSkills", 
    "totalXP", 
    "truncateXP", 
    "validatePassport", 
    "validateSkill", 
    "validateSkillEquipment", 
    "validateSkillUtilization", 
    "vehicleTypeCompDescr"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.tankmen.TankmanDescr._TankmanDescr__findAffordableLevel

- Kind: method
- Signature: (self, currentLevel, skillNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currentLevel", 
      "skillNum"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr._TankmanDescr__initBonusSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr._TankmanDescr__initFromCompactDescr

- Kind: method
- Signature: (self, compactDescr, battleOnly)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "compactDescr", 
      "battleOnly"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1643, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr._TankmanDescr__levelUpLastSkill

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr._TankmanDescr__paramsOnVehicle

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr._TankmanDescr__readSkills

- Kind: method
- Signature: (self, cd, numSkills)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "cd", 
      "numSkills"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1759, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr._updateRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.addSkill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "skillName", 
      "utilizationType", 
      "useFree"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "1", 
      "True"
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.addXP

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "xp", 
      "truncateXP", 
      "isCheckForEfficiency"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.bonusSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

### items.tankmen.TankmanDescr.bonusSkillsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.tankmen.TankmanDescr"
}

### items.tankmen.TankmanDescr.checkCrewRestrictionsByVehicleTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.checkRestrictionsByVehicleTags

- Kind: method
- Signature: (self, restrictionType, errorMessage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restrictionType", 
      "errorMessage"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.checkSkillsRestrictionsByVehicleTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.dropIrrelevantSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.dropSkill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "skillName", 
      "xpReuseFraction", 
      "truncateXP"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0.0", 
      "True"
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.dropSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "xpReuseFraction", 
      "throwIfNoChange", 
      "truncateXP"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0.0", 
      "True", 
      "True"
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.earnedSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

### items.tankmen.TankmanDescr.earnedSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

### items.tankmen.TankmanDescr.freeSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

### items.tankmen.TankmanDescr.freeXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.tankmen.TankmanDescr"
}

### items.tankmen.TankmanDescr.getActiveBonusSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tmanIndx", 
      "vehDescrType"
    ], 
    "code_flags": 24579, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.getActiveSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.getActiveSkillsMask

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tmanIndx", 
      "vehDescrType"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.getBattleXpGainFactor

- Kind: method
- Signature: (self, vehicleType, commanderTutorXpBonusFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleType", 
      "commanderTutorXpBonusFactor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 854, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.getBonusSkillsForRole

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 704, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.getFullSkillsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "withFree", 
      "xp"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      ""
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1035, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.getNewBonusSkillsCount

- Kind: method
- Signature: (self, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "role"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1078, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.getNewSkillsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "fullOnly", 
      "withFree"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "True"
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1054, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.getPassport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.getPossibleBonusSkills

- Kind: method
- Signature: (self, bonusRoles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusRoles"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 697, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.getResidualXpForNextSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "currSkillsCount", 
      "currSkillLevel", 
      "extraXP"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 960, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.getRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1540, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.getRoleBonusSkills

- Kind: method
- Signature: (self, activeRoles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "activeRoles"
    ], 
    "code_flags": 24675, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 661, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.getSkillLevelFromXp

- Kind: method
- Signature: (skillsNum, availableXp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "skillsNum", 
      "availableXp"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 922, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.getSkillsCountFromXp

- Kind: method
- Signature: (availableXp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "availableXp"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 915, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.getSkillsMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.getTotalSkillsProgress

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "withFree", 
      "extraXP"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      "0"
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 991, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.getTotalSkillsProgressPercent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "withFree", 
      "extraXP"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "0"
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.getXpCostForSkillsLevels

- Kind: method
- Signature: (lastSkillLevel, lastSkillSeqNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "lastSkillLevel", 
      "lastSkillSeqNum"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 905, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.gid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

### items.tankmen.TankmanDescr.group

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

### items.tankmen.TankmanDescr.hasMaxEfficiency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "extraXp"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 931, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.hasSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 812, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.irrelevantSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

### items.tankmen.TankmanDescr.isFreeDropSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.isFreeSkillCompletionRequiped

- Kind: method
- Signature: (self, curUtilization)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "curUtilization"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.isMaxSkillXp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "extraXP"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 948, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.isMaxedXp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "extraXP"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 952, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.isOwnVehicleOrPremium

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleDescrType", 
      "isCheckWotPlus"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.isRestorable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

### items.tankmen.TankmanDescr.kpi

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

### items.tankmen.TankmanDescr.lastSkillLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

### items.tankmen.TankmanDescr.lastSkillNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

### items.tankmen.TankmanDescr.lastSkillSeqNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

### items.tankmen.TankmanDescr.levelUpXpCost

- Kind: method
- Signature: (fromSkillLevel, skillSeqNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "fromSkillLevel", 
      "skillSeqNum"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 884, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.makeCompactDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.maxSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

### items.tankmen.TankmanDescr.nativeRoles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

### items.tankmen.TankmanDescr.needEfficiencyXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

### items.tankmen.TankmanDescr.needXpForMaxSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

### items.tankmen.TankmanDescr.needXpForVeteran

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

### items.tankmen.TankmanDescr.newFreeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

### items.tankmen.TankmanDescr.replaceFreeSkill

- Kind: method
- Signature: (self, oldSkillName, newSkillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "oldSkillName", 
      "newSkillName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.replacePassport

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1517, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.respecialize

- Kind: method
- Signature: (self, newVehicleTypeID, newSkillsEfficiency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "newVehicleTypeID", 
      "newSkillsEfficiency"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1422, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.roleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

### items.tankmen.TankmanDescr.roleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

### items.tankmen.TankmanDescr.selectedBonusSkillsCount

- Kind: method
- Signature: (self, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "role"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.selectedFreeSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

### items.tankmen.TankmanDescr.selectedFreeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

### items.tankmen.TankmanDescr.selectedSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

### items.tankmen.TankmanDescr.selectedSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

### items.tankmen.TankmanDescr.skillLevel

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.skillLevels

- Kind: method
- Signature: (self, activeRoles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "activeRoles"
    ], 
    "code_flags": 24675, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.skillUpXpCost

- Kind: method
- Signature: (lastSkillSeqNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "lastSkillSeqNum"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 897, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.skills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

### items.tankmen.TankmanDescr.skillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

### items.tankmen.TankmanDescr.totalBonusSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

### items.tankmen.TankmanDescr.totalMajorSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

### items.tankmen.TankmanDescr.totalXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1095, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.truncateXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.validatePassport

- Kind: method
- Signature: (self, isPremium, isFemale, fnGroupID, firstNameID, lnGroupID, lastNameID, iGroupID, iconID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "isPremium", 
      "isFemale", 
      "fnGroupID", 
      "firstNameID", 
      "lnGroupID", 
      "lastNameID", 
      "iGroupID", 
      "iconID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.validateSkill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "skillName", 
      "utilizationType", 
      "battleOnly"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.validateSkillEquipment

- Kind: method
- Signature: (self, vehDescr, idxInCrew, equipment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehDescr", 
      "idxInCrew", 
      "equipment"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.validateSkillUtilization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanDescr", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "skillName", 
      "utilizationType", 
      "battleOnly"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanDescr.vehicleTypeCompDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanDescr"
}

### items.tankmen.TankmanFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "DISABLE_FIRST_SKILL_RESET", 
    "EXTENDED_VEHICLE_TYPE_ID_FLAG", 
    "HAS_BONUS_SKILLS_FLAG", 
    "HAS_FREE_SKILLS_FLAG", 
    "IS_FEMALE_FLAG", 
    "IS_PREMIUM_FLAG", 
    "MORE_FLAGS_FLAG", 
    "OFFSET_BEFORE_FLAGS", 
    "_len", 
    "extendedVehicleTypeID", 
    "firstSkillResetDisabled", 
    "fromCD", 
    "fromCDWithOffset", 
    "hasBonusSkills", 
    "hasFreeSkills", 
    "isFemale", 
    "isPremium", 
    "len", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.tankmen.TankmanFlags.fromCD

- Kind: method
- Signature: (cls, compactDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "compactDescriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/tankman_flags.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanFlags.fromCDWithOffset

- Kind: method
- Signature: (compactDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanFlags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "compactDescriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/tankman_flags.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.TankmanFlags.len

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.tankmen.TankmanFlags"
}

### items.tankmen.TankmanFlags.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.tankmen.TankmanFlags", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/tankman_flags.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.Tuple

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
    "__builtin__.tuple"
  ]
}

### items.tankmen.VEHICLE_NO_CREW_TRANSFER_PENALTY_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.tankmen.VEHICLE_WOT_PLUS_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.tankmen._CREW_BOOKS_XML_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.tankmen._CREW_SKINS_XML_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.tankmen._LEVELUP_K1

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### items.tankmen._LEVELUP_K2

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### items.tankmen._createNationsConfig

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen._g_crewSkinsConfig

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### items.tankmen._g_tankmenGroupNames

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

### items.tankmen._g_totalFirstSkillXpCost

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.tankmen._getItemByCompactDescr

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "compactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 2613, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen._makeLevelXpCosts

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 2261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen._makeSkillXpCosts

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 2274, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.acceptOn

- Kind: function
- Signature: (key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "key", 
      "value"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/items/passports.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.bisectLE

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "a", 
      "v", 
      "lo", 
      "hi"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0", 
      ""
    ], 
    "filename": "scripts/common/helpers_common.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.chain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.tankmen.crewMemberPreviewProducer

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "nationID", 
      "isPremium", 
      "vehicleTypeID", 
      "role"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "", 
      ""
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.defaultdict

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
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### items.tankmen.distinctFrom

- Kind: function
- Signature: (old=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "old"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/items/passports.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.findBestGroupByGroupIDs

- Kind: function
- Signature: (firstNameGroupID, lastNameGroupID, iconGroupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "firstNameGroupID", 
      "lastNameGroupID", 
      "iconGroupID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 2206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.findGroupsByIDs

- Kind: function
- Signature: (groups, isFemale, firstNameID, secondNameID, iconID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "groups", 
      "isFemale", 
      "firstNameID", 
      "secondNameID", 
      "iconID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 2160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.fixObsoleteNames

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "compactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 541, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.generateCompactDescr

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 11, 
    "argument_names": [
      "passport", 
      "vehicleTypeID", 
      "role", 
      "roleLevel", 
      "skills", 
      "lastSkillLevel", 
      "dossierCompactDescr", 
      "freeSkills", 
      "initialXP", 
      "skillsEfficiencyXP", 
      "rolesBonusSkills"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "100", 
      "<default:__builtin__.tuple>", 
      "100", 
      "", 
      "<default:__builtin__.tuple>", 
      "0", 
      "100000", 
      ""
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.generatePassport

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "nationID", 
      "isPremium"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.generateRecruitToken

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "group", 
      "sourceID", 
      "nationList", 
      "isPremium", 
      "freeXP", 
      "skills", 
      "lastSkillLevel", 
      "freeSkills", 
      "roleLevel", 
      "roles"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "<default:__builtin__.tuple>", 
      "True", 
      "0", 
      "<default:__builtin__.tuple>", 
      "100", 
      "<default:__builtin__.tuple>", 
      "100", 
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 2444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.generateSkills

- Kind: function
- Signature: (role, skillsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "role", 
      "skillsMask"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.generateTankmen

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "nationID", 
      "vehicleTypeID", 
      "roles", 
      "isPremium", 
      "roleLevel", 
      "skillsMask", 
      "isPreview", 
      "freeXP", 
      "presetSkillsRoless"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "0", 
      "False"
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.getCommanderGroup

- Kind: function
- Signature: (crewDescrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "crewDescrs"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 2031, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.getCommanderInfo

- Kind: function
- Signature: (crewDescrs, crewInvIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "crewDescrs", 
      "crewInvIDs"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 2014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.getCommanderSkinID

- Kind: function
- Signature: (crewDescs, crewIDs, crewSkins)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "crewDescs", 
      "crewIDs", 
      "crewSkins"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 2072, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.getCrewGroups

- Kind: function
- Signature: (crewDescrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "crewDescrs"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 2043, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.getGroupTags

- Kind: function
- Signature: (nationID, isPremium, isFemale, firstNameID, secondNameID, iconID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "nationID", 
      "isPremium", 
      "isFemale", 
      "firstNameID", 
      "secondNameID", 
      "iconID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 2219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.getItemByCompactDescr

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "compactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 2631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.getLessMasteredIDX

- Kind: function
- Signature: (tankmenDescrs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tankmenDescrs"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 2720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.getNationConfig

- Kind: function
- Signature: (nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "nationID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.getNationGroups

- Kind: function
- Signature: (nationID, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "nationID", 
      "isPremium"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 2150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.getNextUniqueID

- Kind: function
- Signature: (databaseID, lastID, nationID, isPremium, groupID, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "databaseID", 
      "lastID", 
      "nationID", 
      "isPremium", 
      "groupID", 
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.getNextUniqueIDs

- Kind: function
- Signature: (databaseID, lastFirstNameID, lastLastNameID, lastIconID, nationID, isPremium, fnGroupID, lnGroupID, iGroupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "databaseID", 
      "lastFirstNameID", 
      "lastLastNameID", 
      "lastIconID", 
      "nationID", 
      "isPremium", 
      "fnGroupID", 
      "lnGroupID", 
      "iGroupID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.getRecruitInfoFromToken

- Kind: function
- Signature: (tokenName, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tokenName"
    ], 
    "code_flags": 24651, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 2289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### items.tankmen.getSkillRoleType

- Kind: function
- Signature: (skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "skillName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 2705, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.getSkillsConfig

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.getSkillsMask

- Kind: function
- Signature: (skills)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "skills"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.getSpecialVoiceTag

- Kind: function
- Signature: (tankman, specialSoundCtrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "tankman", 
      "specialSoundCtrl"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 2099, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.getTankmanDeviceNameByIdxInCrew

- Kind: function
- Signature: (idxInCrew, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "idxInCrew", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 2598, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.getTankmanGroup

- Kind: function
- Signature: (tankmanDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tankmanDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 2058, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.getTankmenGroupNames

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.getTankmenWithTag

- Kind: function
- Signature: (nationID, isPremium, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "nationID", 
      "isPremium", 
      "tag"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 2086, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.getTokenFromRecruitInfo

- Kind: function
- Signature: (recruit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "recruit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 2532, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.hasTagInTankmenGroup

- Kind: function
- Signature: (nationID, groupID, isPremium, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "nationID", 
      "groupID", 
      "isPremium", 
      "tag"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1980, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.init

- Kind: function
- Signature: (preloadEverything, pricesToCollect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "preloadEverything", 
      "pricesToCollect"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.isItemWithCompactDescrExist

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "compactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 2640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.isRestorable

- Kind: function
- Signature: (tankmanCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tankmanCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1967, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.iterAffectedRolesByEquipment

- Kind: function
- Signature: (vehDescr, idxInCrew, equipment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vehDescr", 
      "idxInCrew", 
      "equipment"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 2647, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.makeTmanDescrByTmanData

- Kind: function
- Signature: (tmanData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tmanData"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1845, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.map

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

imap(func, *iterables) --> imap object

Make an iterator that computes the function using arguments from
each of the iterables.  Like map() except that it returns
an iterator instead of a list and that it stops when the shortest
iterable is exhausted instead of filling in None for shorter
iterables.

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.tankmen.maxAttempts

- Kind: function
- Signature: (count=1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "count"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "1"
    ], 
    "filename": "scripts/common/items/passports.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.ownVehicleHasTags

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "tankmanCD", 
      "tags"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 1974, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.packByte

- Kind: function
- Signature: (code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "code"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/struct_helpers.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.parseIntCompactDescr

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "compactDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.parseNationSpecAndRole

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "compactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.tankmen.passportProducer

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "nationID", 
      "isPremium"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.passport_generator

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "nationID", 
      "isPremium", 
      "method"
    ], 
    "code_flags": 16487, 
    "defaults": [
      "False", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/common/items/passports.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### items.tankmen.presetSkillsFromCfg

- Kind: function
- Signature: (roles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "roles"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.readCrewBooksCacheFromXML

- Kind: function
- Signature: (pricesCache, cache, folder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "pricesCache", 
      "cache", 
      "folder"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/crewBooks_readers.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.readCrewSkinsCacheFromXML

- Kind: function
- Signature: (pricesCache, cache, folder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "pricesCache", 
      "cache", 
      "folder"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/readers/crewSkins_readers.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.round_py2_style_int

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

### items.tankmen.s

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.tankmen.sortTankmanRoles

- Kind: function
- Signature: (roles, rolesOrder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "roles", 
      "rolesOrder"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.stripNonBattle

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "compactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 479, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.tankmenGroupCanChangeRole

- Kind: function
- Signature: (nationID, groupID, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "nationID", 
      "groupID", 
      "isPremium"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 2131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.tankmenGroupHasRole

- Kind: function
- Signature: (nationID, groupID, isPremium, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "nationID", 
      "groupID", 
      "isPremium", 
      "role"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 2113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.unpackByte

- Kind: function
- Signature: (char)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "char"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/struct_helpers.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.unpackCrewParams

- Kind: function
- Signature: (crewGroup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "crewGroup"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 2000, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.validateCrewToLearnCrewBook

- Kind: function
- Signature: (crew, vehTypeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "crew", 
      "vehTypeCompDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/tankmen.py", 
    "first_line": 2553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.tankmen.viewitems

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

### items.tankmen.viewvalues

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

### items.tankmen.x

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.tankmen.xrange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.tankmen.zip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

izip(iter1 [,iter2 [...]]) --> izip object

Return a izip object whose .next() method returns a tuple where
the i-th element comes from the i-th iterable argument.  The .next()
method continues until the shortest iterable in the argument sequence
is exhausted and then it raises StopIteration.  Works like the zip()
function but consumes less memory by returning an iterator instead of
a list.

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- items.tankmen.Cache — DECLARES_METHOD → items.tankmen.Cache.crewBooks (Runtime class dictionary)
- items.tankmen.Cache — DECLARES_METHOD → items.tankmen.Cache.crewSkins (Runtime class dictionary)
- items.tankmen.Cache — DECLARES_METHOD → items.tankmen.Cache.initCrewBooks (Runtime class dictionary)
- items.tankmen.Cache — DECLARES_METHOD → items.tankmen.Cache.initCrewSkins (Runtime class dictionary)
- items.tankmen.Cache — INHERITS → __builtin__.object (Runtime class __bases__)
- items.tankmen.CrewBooksCache — DECLARES_METHOD → items.tankmen.CrewBooksCache.getCrewBookExp (Runtime class dictionary)
- items.tankmen.CrewBooksCache — DECLARES_METHOD → items.tankmen.CrewBooksCache.validateBookPersonality (Runtime class dictionary)
- items.tankmen.CrewBooksCache — DECLARES_METHOD → items.tankmen.CrewBooksCache.validateCrewBookNation (Runtime class dictionary)
- items.tankmen.CrewBooksCache — INHERITS → __builtin__.object (Runtime class __bases__)
- items.tankmen.CrewSkinsCache — DECLARES_METHOD → items.tankmen.CrewSkinsCache._validateItem (Runtime class dictionary)
- items.tankmen.CrewSkinsCache — DECLARES_METHOD → items.tankmen.CrewSkinsCache.validateCrewSkin (Runtime class dictionary)
- items.tankmen.CrewSkinsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- items.tankmen.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- items.tankmen.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- items.tankmen.List — INHERITS → __builtin__.list (Runtime class __bases__)
- items.tankmen.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- items.tankmen.OperationsRestrictions — DECLARES_METHOD → items.tankmen.OperationsRestrictions.isPassportReplacementForbidden (Runtime class dictionary)
- items.tankmen.OperationsRestrictions — INHERITS → __builtin__.object (Runtime class __bases__)
- items.tankmen.PassportCache — INHERITS → __builtin__.list (Runtime class __bases__)
- items.tankmen.Sequence — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- items.tankmen.Sequence — INHERITS → _abcoll.Sized (Runtime class __bases__)
- items.tankmen.Sequence — INHERITS → typing.Container (Runtime class __bases__)
- items.tankmen.Sequence — INHERITS → typing.Iterable (Runtime class __bases__)
- items.tankmen.Set — INHERITS → __builtin__.set (Runtime class __bases__)
- items.tankmen.Set — INHERITS → typing.MutableSet (Runtime class __bases__)
- items.tankmen.SkillUtilization — INHERITS → __builtin__.object (Runtime class __bases__)
- items.tankmen.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr._TankmanDescr__findAffordableLevel (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr._TankmanDescr__initBonusSkillLevels (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr._TankmanDescr__initFromCompactDescr (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr._TankmanDescr__levelUpLastSkill (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr._TankmanDescr__paramsOnVehicle (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr._TankmanDescr__readSkills (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr._updateRank (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.addSkill (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.addXP (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.checkCrewRestrictionsByVehicleTags (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.checkRestrictionsByVehicleTags (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.checkSkillsRestrictionsByVehicleTags (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.dropIrrelevantSkills (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.dropSkill (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.dropSkills (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.getActiveBonusSkills (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.getActiveSkills (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.getActiveSkillsMask (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.getBattleXpGainFactor (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.getBonusSkillsForRole (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.getFullSkillsCount (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.getNewBonusSkillsCount (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.getNewSkillsCount (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.getPassport (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.getPossibleBonusSkills (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.getResidualXpForNextSkillLevel (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.getRestrictions (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.getRoleBonusSkills (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.getSkillLevelFromXp (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.getSkillsCountFromXp (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.getSkillsMask (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.getTotalSkillsProgress (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.getTotalSkillsProgressPercent (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.getXpCostForSkillsLevels (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.hasMaxEfficiency (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.hasSkills (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.isFreeDropSkills (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.isFreeSkillCompletionRequiped (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.isMaxSkillXp (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.isMaxedXp (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.isOwnVehicleOrPremium (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.isRestorable (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.levelUpXpCost (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.makeCompactDescr (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.replaceFreeSkill (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.replacePassport (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.respecialize (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.selectedBonusSkillsCount (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.skillLevel (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.skillLevels (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.skillUpXpCost (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.totalXP (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.truncateXP (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.validatePassport (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.validateSkill (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.validateSkillEquipment (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_METHOD → items.tankmen.TankmanDescr.validateSkillUtilization (Runtime class dictionary)
- items.tankmen.TankmanDescr — DECLARES_PROPERTY → items.tankmen.TankmanDescr.bonusSkills (Runtime property descriptor)
- items.tankmen.TankmanDescr — DECLARES_PROPERTY → items.tankmen.TankmanDescr.bonusSkillsLevels (Runtime property descriptor)
- items.tankmen.TankmanDescr — DECLARES_PROPERTY → items.tankmen.TankmanDescr.earnedSkills (Runtime property descriptor)
- items.tankmen.TankmanDescr — DECLARES_PROPERTY → items.tankmen.TankmanDescr.earnedSkillsCount (Runtime property descriptor)
- items.tankmen.TankmanDescr — DECLARES_PROPERTY → items.tankmen.TankmanDescr.freeSkills (Runtime property descriptor)
- items.tankmen.TankmanDescr — DECLARES_PROPERTY → items.tankmen.TankmanDescr.freeXP (Runtime property descriptor)
- items.tankmen.TankmanDescr — DECLARES_PROPERTY → items.tankmen.TankmanDescr.gid (Runtime property descriptor)
- items.tankmen.TankmanDescr — DECLARES_PROPERTY → items.tankmen.TankmanDescr.group (Runtime property descriptor)
- items.tankmen.TankmanDescr — DECLARES_PROPERTY → items.tankmen.TankmanDescr.irrelevantSkills (Runtime property descriptor)
- items.tankmen.TankmanDescr — DECLARES_PROPERTY → items.tankmen.TankmanDescr.isUnique (Runtime property descriptor)
- items.tankmen.TankmanDescr — DECLARES_PROPERTY → items.tankmen.TankmanDescr.kpi (Runtime property descriptor)
- items.tankmen.TankmanDescr — DECLARES_PROPERTY → items.tankmen.TankmanDescr.lastSkillLevel (Runtime property descriptor)
- items.tankmen.TankmanDescr — DECLARES_PROPERTY → items.tankmen.TankmanDescr.lastSkillNumber (Runtime property descriptor)
- items.tankmen.TankmanDescr — DECLARES_PROPERTY → items.tankmen.TankmanDescr.lastSkillSeqNumber (Runtime property descriptor)
- items.tankmen.TankmanDescr — DECLARES_PROPERTY → items.tankmen.TankmanDescr.maxSkillsCount (Runtime property descriptor)
- items.tankmen.TankmanDescr — DECLARES_PROPERTY → items.tankmen.TankmanDescr.nativeRoles (Runtime property descriptor)
- items.tankmen.TankmanDescr — DECLARES_PROPERTY → items.tankmen.TankmanDescr.needEfficiencyXP (Runtime property descriptor)
- items.tankmen.TankmanDescr — DECLARES_PROPERTY → items.tankmen.TankmanDescr.needXpForMaxSkills (Runtime property descriptor)
- items.tankmen.TankmanDescr — DECLARES_PROPERTY → items.tankmen.TankmanDescr.needXpForVeteran (Runtime property descriptor)
- items.tankmen.TankmanDescr — DECLARES_PROPERTY → items.tankmen.TankmanDescr.newFreeSkillsCount (Runtime property descriptor)
- items.tankmen.TankmanDescr — DECLARES_PROPERTY → items.tankmen.TankmanDescr.roleID (Runtime property descriptor)
- items.tankmen.TankmanDescr — DECLARES_PROPERTY → items.tankmen.TankmanDescr.roleLevel (Runtime property descriptor)
- items.tankmen.TankmanDescr — DECLARES_PROPERTY → items.tankmen.TankmanDescr.selectedFreeSkills (Runtime property descriptor)
- items.tankmen.TankmanDescr — DECLARES_PROPERTY → items.tankmen.TankmanDescr.selectedFreeSkillsCount (Runtime property descriptor)
- items.tankmen.TankmanDescr — DECLARES_PROPERTY → items.tankmen.TankmanDescr.selectedSkills (Runtime property descriptor)
- items.tankmen.TankmanDescr — DECLARES_PROPERTY → items.tankmen.TankmanDescr.selectedSkillsCount (Runtime property descriptor)
- items.tankmen.TankmanDescr — DECLARES_PROPERTY → items.tankmen.TankmanDescr.skills (Runtime property descriptor)
- items.tankmen.TankmanDescr — DECLARES_PROPERTY → items.tankmen.TankmanDescr.skillsEfficiency (Runtime property descriptor)
- items.tankmen.TankmanDescr — DECLARES_PROPERTY → items.tankmen.TankmanDescr.totalBonusSkills (Runtime property descriptor)
- items.tankmen.TankmanDescr — DECLARES_PROPERTY → items.tankmen.TankmanDescr.totalMajorSkills (Runtime property descriptor)
- items.tankmen.TankmanDescr — DECLARES_PROPERTY → items.tankmen.TankmanDescr.vehicleTypeCompDescr (Runtime property descriptor)
- items.tankmen.TankmanDescr — INHERITS → __builtin__.object (Runtime class __bases__)
- items.tankmen.TankmanFlags — DECLARES_METHOD → items.tankmen.TankmanFlags.fromCD (Runtime class dictionary)
- items.tankmen.TankmanFlags — DECLARES_METHOD → items.tankmen.TankmanFlags.fromCDWithOffset (Runtime class dictionary)
- items.tankmen.TankmanFlags — DECLARES_METHOD → items.tankmen.TankmanFlags.pack (Runtime class dictionary)
- items.tankmen.TankmanFlags — DECLARES_PROPERTY → items.tankmen.TankmanFlags.len (Runtime property descriptor)
- items.tankmen.TankmanFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- items.tankmen.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.tankmen.chain — INHERITS → __builtin__.object (Runtime class __bases__)
- items.tankmen.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- items.tankmen.map — INHERITS → __builtin__.object (Runtime class __bases__)
- items.tankmen.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- items.tankmen.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- items.tankmen.zip — INHERITS → __builtin__.object (Runtime class __bases__)
- items.tankmen — EXPOSES_RUNTIME_INSTANCE → items.ITEM_TYPES (Instance found in module global namespace)
- items.tankmen — IMPORTS → items.components.crew_books_constants (Runtime module namespace reference)
- items.tankmen — IMPORTS → items.components.crew_skins_constants (Runtime module namespace reference)
- items.tankmen — IMPORTS → items.components.skills_components (Runtime module namespace reference)
- items.tankmen — IMPORTS → items.components.skills_constants (Runtime module namespace reference)
- items.tankmen — IMPORTS → items.components.tankmen_components (Runtime module namespace reference)
- items.tankmen — IMPORTS → items.readers.skills_readers (Runtime module namespace reference)
- items.tankmen — IMPORTS → items.readers.tankmen_readers (Runtime module namespace reference)
- items.tankmen — IMPORTS → items.tankmen_cfg (Runtime module namespace reference)
- items.tankmen — IMPORTS → items.vehicles (Runtime module namespace reference)
- items.tankmen — IMPORTS → math (Runtime module namespace reference)
- items.tankmen — IMPORTS → nations (Runtime module namespace reference)
- items.tankmen — IMPORTS → persistent_data_cache_common (Runtime module namespace reference)
- items.tankmen — IMPORTS → random (Runtime module namespace reference)
- items.tankmen — IMPORTS → struct (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:58:38Z | runtime_introspection | Read-only REPL inventory: 221 symbols and 143 relationships.
