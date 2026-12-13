# items.VehicleDescrCrew runtime API

- Module: items.VehicleDescrCrew
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:51Z
- Symbols: 85
- Resources: 0

## Runtime symbols

### items.VehicleDescrCrew

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "CREW_CONTEXT_FORCE_UPDATE_INDEX", 
    "CombinedCrewSkill", 
    "CrewContextArgs", 
    "Dict", 
    "GroupSkillProcessorArgs", 
    "IS_CLIENT", 
    "Iterator", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "List", 
    "PerkData", 
    "ROLES_BY_SKILLS", 
    "SKIP_SE_PERKS", 
    "Set", 
    "SkillEquipment", 
    "SkillProcessorArgs", 
    "SoftException", 
    "Tuple", 
    "VehicleDescrCrew", 
    "_ADDITIVE_FACTORS", 
    "_COMPLEX_FACTORS", 
    "_DO_DEBUG_LOG", 
    "absolute_import", 
    "division", 
    "isclose", 
    "old_div", 
    "perks", 
    "round_py2_style", 
    "tankmen", 
    "vehicles", 
    "viewitems"
  ]
}

### items.VehicleDescrCrew.CREW_CONTEXT_FORCE_UPDATE_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### items.VehicleDescrCrew.CombinedCrewSkill

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_floatLevel", 
    "boosterMultiplier", 
    "hasActiveTankmanForBooster", 
    "isActive", 
    "isTankmanActive", 
    "level", 
    "levelIncrease", 
    "skillsEfficiency", 
    "tankmanLevel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.VehicleDescrCrew.CombinedCrewSkill._floatLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.CombinedCrewSkill"
}

### items.VehicleDescrCrew.CombinedCrewSkill.isActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.VehicleDescrCrew.CombinedCrewSkill"
}

### items.VehicleDescrCrew.CombinedCrewSkill.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.VehicleDescrCrew.CombinedCrewSkill"
}

### items.VehicleDescrCrew.CrewContextArgs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "constants.CrewContextArgs"
  ]
}

### items.VehicleDescrCrew.Dict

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

### items.VehicleDescrCrew.GroupSkillProcessorArgs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "baseAvgLevel", 
    "factor", 
    "skillEfficiency"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.VehicleDescrCrew.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.VehicleDescrCrew.Iterator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Iterator", 
    "typing.Iterable"
  ]
}

### items.VehicleDescrCrew.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.VehicleDescrCrew.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.VehicleDescrCrew.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.VehicleDescrCrew.List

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
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### items.VehicleDescrCrew.PerkData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "constants.PerkData"
  ]
}

### items.VehicleDescrCrew.Set

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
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

### items.VehicleDescrCrew.SkillEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_readConfig", 
    "perkLevelMultiplier", 
    "skillName", 
    "updateCrewSkill"
  ], 
  "bases": [
    "items.artefacts.Equipment"
  ]
}

### items.VehicleDescrCrew.SkillEquipment._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.SkillEquipment"
}

### items.VehicleDescrCrew.SkillEquipment.updateCrewSkill

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.SkillEquipment"
}

### items.VehicleDescrCrew.SkillProcessorArgs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_isZeroLevelActive", 
    "hasActiveTankmanForBooster", 
    "isActive", 
    "isBoostedSkill", 
    "isBoosterApplicable", 
    "isFire", 
    "isSkillActive", 
    "level", 
    "levelIncrease", 
    "skillConfig", 
    "skillsEfficiency", 
    "tankmenSkillConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.VehicleDescrCrew.SkillProcessorArgs._isZeroLevelActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.SkillProcessorArgs"
}

### items.VehicleDescrCrew.SkillProcessorArgs.isBoosterApplicable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.SkillProcessorArgs"
}

### items.VehicleDescrCrew.SkillProcessorArgs.isSkillActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.SkillProcessorArgs"
}

### items.VehicleDescrCrew.SoftException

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

### items.VehicleDescrCrew.Tuple

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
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

### items.VehicleDescrCrew.VehicleDescrCrew

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 59, 
  "attribute_names": [
    "_VehicleDescrCrew__getUniqueArenaID", 
    "_VehicleDescrCrew__getVehicleID", 
    "_addDuplicateRoles", 
    "_addSkillEquipmentRoles", 
    "_addTankmanSkillRoles", 
    "_buildFactors", 
    "_calcLeverIncreaseForNonCommander", 
    "_calculateLevelIncreaseByBrotherhood", 
    "_calculateSkillEfficiencies", 
    "_calculateTutorAddition", 
    "_computeSummSkillLevel", 
    "_crewComp", 
    "_factorsDirty", 
    "_findBestTankmanForSkill", 
    "_getCrewForSkillBooster", 
    "_getEquipmentIdsFromAmmoIter", 
    "_getSkillEquipmentForVehicle", 
    "_getSkillsEfficiencyByCrewIdx", 
    "_hasActiveTankmanForBooster", 
    "_isPerkActive", 
    "_processSkills", 
    "_process_commander_eagleEye", 
    "_process_perk", 
    "_process_radioman_finder", 
    "_setFactor", 
    "_skillProcessors", 
    "_updateCamouflageFactors", 
    "_updateCommanderFactors", 
    "_updateCommanderTutorNotifications", 
    "_updateDriverFactors", 
    "_updateGunnerFactors", 
    "_updateLoaderFactors", 
    "_updateRadiomanFactors", 
    "_updateRepairFactors", 
    "_validateAndComputeCrew", 
    "boostSkillBy", 
    "callSkillProcessor", 
    "camouflageFactor", 
    "checkPerksOverLimitForBooster", 
    "collectDefaultCrewData", 
    "contractSkillProcessor", 
    "discardSkillBoostBy", 
    "extendAffectedCrew", 
    "extendAffectedTankman", 
    "extendSkillProcessor", 
    "isCrewActive", 
    "modifySkillProcessors", 
    "onCollectFactors", 
    "onCollectShotDispersionFactors", 
    "recalculateSkills", 
    "recomputeSkill", 
    "saveLastUsedPerkLevel", 
    "skills", 
    "useCachedLevelIncrease"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.VehicleDescrCrew.VehicleDescrCrew._VehicleDescrCrew__getUniqueArenaID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew._VehicleDescrCrew__getVehicleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew._addDuplicateRoles

- Kind: method
- Signature: (self, skillConfig, tm_skills, tm_perks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew._addSkillEquipmentRoles

- Kind: method
- Signature: (self, vehicleDescr, tmanIdxInCrew, tmanRoles, tmanDescr, skillConfig, skillBoosters, tm_skills, tm_perks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew._addTankmanSkillRoles

- Kind: method
- Signature: (self, tmanIdxInCrew, tmanRoles, tmanDescr, skillConfig, activeSkills, tm_skills, tm_perks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew._buildFactors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew._calcLeverIncreaseForNonCommander

- Kind: method
- Signature: (self, commonLevelIncrease)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew._calculateLevelIncreaseByBrotherhood

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew._calculateSkillEfficiencies

- Kind: method
- Signature: (self, commonLevelIncrease, nonCommanderLevelIncrease)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew._calculateTutorAddition

- Kind: method
- Signature: (self, commonLevelIncrease)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew._computeSummSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew._crewComp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew._factorsDirty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew._findBestTankmanForSkill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew._getCrewForSkillBooster

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew._getEquipmentIdsFromAmmoIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew._getSkillEquipmentForVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew._getSkillsEfficiencyByCrewIdx

- Kind: method
- Signature: (self, crewIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew._hasActiveTankmanForBooster

- Kind: method
- Signature: (self, skillData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew._isPerkActive

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew._processSkills

- Kind: method
- Signature: (self, skillEfficiencies, commonLevelIncrease, nonCommanderLevelIncrease)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew._process_commander_eagleEye

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew._process_perk

- Kind: method
- Signature: (self, a, argName, factorName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew._process_radioman_finder

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew._setFactor

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew._updateCamouflageFactors

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew._updateCommanderFactors

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew._updateCommanderTutorNotifications

- Kind: method
- Signature: (self, tutorAddition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew._updateDriverFactors

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew._updateGunnerFactors

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew._updateLoaderFactors

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew._updateRadiomanFactors

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew._updateRepairFactors

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew._validateAndComputeCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew.boostSkillBy

- Kind: method
- Signature: (self, equipment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew.callSkillProcessor

- Kind: method
- Signature: (self, skillName, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew.camouflageFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew.checkPerksOverLimitForBooster

- Kind: method
- Signature: (self, equipment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew.collectDefaultCrewData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew.contractSkillProcessor

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew.discardSkillBoostBy

- Kind: method
- Signature: (self, equipment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew.extendAffectedCrew

- Kind: method
- Signature: (indexLevels, affectedCrew)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew.extendAffectedTankman

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew.extendSkillProcessor

- Kind: method
- Signature: (self, skillName, skillData, skillProcessor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew.isCrewActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew.modifySkillProcessors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew.onCollectFactors

- Kind: method
- Signature: (self, factors)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew.onCollectShotDispersionFactors

- Kind: method
- Signature: (self, factors)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew.recalculateSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew.recomputeSkill

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew.saveLastUsedPerkLevel

- Kind: method
- Signature: (self, perkID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew.skills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew.VehicleDescrCrew.useCachedLevelIncrease

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew"
}

### items.VehicleDescrCrew._DO_DEBUG_LOG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.VehicleDescrCrew.isclose

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.VehicleDescrCrew.old_div

- Kind: function
- Signature: (a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.VehicleDescrCrew.round_py2_style

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### items.VehicleDescrCrew.viewitems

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

- items.VehicleDescrCrew.CombinedCrewSkill — DECLARES_METHOD → items.VehicleDescrCrew.CombinedCrewSkill._floatLevel (Runtime class dictionary)
- items.VehicleDescrCrew.CombinedCrewSkill — DECLARES_PROPERTY → items.VehicleDescrCrew.CombinedCrewSkill.isActive (Runtime property descriptor)
- items.VehicleDescrCrew.CombinedCrewSkill — DECLARES_PROPERTY → items.VehicleDescrCrew.CombinedCrewSkill.level (Runtime property descriptor)
- items.VehicleDescrCrew.CombinedCrewSkill — INHERITS → __builtin__.object (Runtime class __bases__)
- items.VehicleDescrCrew.CrewContextArgs — INHERITS → constants.CrewContextArgs (Runtime class __bases__)
- items.VehicleDescrCrew.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- items.VehicleDescrCrew.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- items.VehicleDescrCrew.GroupSkillProcessorArgs — INHERITS → __builtin__.object (Runtime class __bases__)
- items.VehicleDescrCrew.Iterator — INHERITS → _abcoll.Iterator (Runtime class __bases__)
- items.VehicleDescrCrew.Iterator — INHERITS → typing.Iterable (Runtime class __bases__)
- items.VehicleDescrCrew.List — INHERITS → __builtin__.list (Runtime class __bases__)
- items.VehicleDescrCrew.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- items.VehicleDescrCrew.PerkData — INHERITS → constants.PerkData (Runtime class __bases__)
- items.VehicleDescrCrew.Set — INHERITS → __builtin__.set (Runtime class __bases__)
- items.VehicleDescrCrew.Set — INHERITS → typing.MutableSet (Runtime class __bases__)
- items.VehicleDescrCrew.SkillEquipment — DECLARES_METHOD → items.VehicleDescrCrew.SkillEquipment._readConfig (Runtime class dictionary)
- items.VehicleDescrCrew.SkillEquipment — DECLARES_METHOD → items.VehicleDescrCrew.SkillEquipment.updateCrewSkill (Runtime class dictionary)
- items.VehicleDescrCrew.SkillEquipment — INHERITS → items.artefacts.Equipment (Runtime class __bases__)
- items.VehicleDescrCrew.SkillProcessorArgs — DECLARES_METHOD → items.VehicleDescrCrew.SkillProcessorArgs._isZeroLevelActive (Runtime class dictionary)
- items.VehicleDescrCrew.SkillProcessorArgs — DECLARES_METHOD → items.VehicleDescrCrew.SkillProcessorArgs.isBoosterApplicable (Runtime class dictionary)
- items.VehicleDescrCrew.SkillProcessorArgs — DECLARES_METHOD → items.VehicleDescrCrew.SkillProcessorArgs.isSkillActive (Runtime class dictionary)
- items.VehicleDescrCrew.SkillProcessorArgs — INHERITS → __builtin__.object (Runtime class __bases__)
- items.VehicleDescrCrew.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- items.VehicleDescrCrew.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_METHOD → items.VehicleDescrCrew.VehicleDescrCrew._VehicleDescrCrew__getUniqueArenaID (Runtime class dictionary)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_METHOD → items.VehicleDescrCrew.VehicleDescrCrew._VehicleDescrCrew__getVehicleID (Runtime class dictionary)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_METHOD → items.VehicleDescrCrew.VehicleDescrCrew._addDuplicateRoles (Runtime class dictionary)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_METHOD → items.VehicleDescrCrew.VehicleDescrCrew._addSkillEquipmentRoles (Runtime class dictionary)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_METHOD → items.VehicleDescrCrew.VehicleDescrCrew._addTankmanSkillRoles (Runtime class dictionary)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_METHOD → items.VehicleDescrCrew.VehicleDescrCrew._buildFactors (Runtime class dictionary)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_METHOD → items.VehicleDescrCrew.VehicleDescrCrew._calcLeverIncreaseForNonCommander (Runtime class dictionary)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_METHOD → items.VehicleDescrCrew.VehicleDescrCrew._calculateLevelIncreaseByBrotherhood (Runtime class dictionary)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_METHOD → items.VehicleDescrCrew.VehicleDescrCrew._calculateSkillEfficiencies (Runtime class dictionary)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_METHOD → items.VehicleDescrCrew.VehicleDescrCrew._calculateTutorAddition (Runtime class dictionary)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_METHOD → items.VehicleDescrCrew.VehicleDescrCrew._computeSummSkillLevel (Runtime class dictionary)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_METHOD → items.VehicleDescrCrew.VehicleDescrCrew._crewComp (Runtime class dictionary)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_METHOD → items.VehicleDescrCrew.VehicleDescrCrew._findBestTankmanForSkill (Runtime class dictionary)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_METHOD → items.VehicleDescrCrew.VehicleDescrCrew._getCrewForSkillBooster (Runtime class dictionary)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_METHOD → items.VehicleDescrCrew.VehicleDescrCrew._getEquipmentIdsFromAmmoIter (Runtime class dictionary)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_METHOD → items.VehicleDescrCrew.VehicleDescrCrew._getSkillEquipmentForVehicle (Runtime class dictionary)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_METHOD → items.VehicleDescrCrew.VehicleDescrCrew._getSkillsEfficiencyByCrewIdx (Runtime class dictionary)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_METHOD → items.VehicleDescrCrew.VehicleDescrCrew._hasActiveTankmanForBooster (Runtime class dictionary)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_METHOD → items.VehicleDescrCrew.VehicleDescrCrew._isPerkActive (Runtime class dictionary)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_METHOD → items.VehicleDescrCrew.VehicleDescrCrew._processSkills (Runtime class dictionary)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_METHOD → items.VehicleDescrCrew.VehicleDescrCrew._process_commander_eagleEye (Runtime class dictionary)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_METHOD → items.VehicleDescrCrew.VehicleDescrCrew._process_perk (Runtime class dictionary)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_METHOD → items.VehicleDescrCrew.VehicleDescrCrew._process_radioman_finder (Runtime class dictionary)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_METHOD → items.VehicleDescrCrew.VehicleDescrCrew._setFactor (Runtime class dictionary)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_METHOD → items.VehicleDescrCrew.VehicleDescrCrew._updateCamouflageFactors (Runtime class dictionary)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_METHOD → items.VehicleDescrCrew.VehicleDescrCrew._updateCommanderFactors (Runtime class dictionary)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_METHOD → items.VehicleDescrCrew.VehicleDescrCrew._updateCommanderTutorNotifications (Runtime class dictionary)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_METHOD → items.VehicleDescrCrew.VehicleDescrCrew._updateDriverFactors (Runtime class dictionary)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_METHOD → items.VehicleDescrCrew.VehicleDescrCrew._updateGunnerFactors (Runtime class dictionary)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_METHOD → items.VehicleDescrCrew.VehicleDescrCrew._updateLoaderFactors (Runtime class dictionary)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_METHOD → items.VehicleDescrCrew.VehicleDescrCrew._updateRadiomanFactors (Runtime class dictionary)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_METHOD → items.VehicleDescrCrew.VehicleDescrCrew._updateRepairFactors (Runtime class dictionary)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_METHOD → items.VehicleDescrCrew.VehicleDescrCrew._validateAndComputeCrew (Runtime class dictionary)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_METHOD → items.VehicleDescrCrew.VehicleDescrCrew.boostSkillBy (Runtime class dictionary)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_METHOD → items.VehicleDescrCrew.VehicleDescrCrew.callSkillProcessor (Runtime class dictionary)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_METHOD → items.VehicleDescrCrew.VehicleDescrCrew.checkPerksOverLimitForBooster (Runtime class dictionary)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_METHOD → items.VehicleDescrCrew.VehicleDescrCrew.collectDefaultCrewData (Runtime class dictionary)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_METHOD → items.VehicleDescrCrew.VehicleDescrCrew.contractSkillProcessor (Runtime class dictionary)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_METHOD → items.VehicleDescrCrew.VehicleDescrCrew.discardSkillBoostBy (Runtime class dictionary)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_METHOD → items.VehicleDescrCrew.VehicleDescrCrew.extendAffectedCrew (Runtime class dictionary)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_METHOD → items.VehicleDescrCrew.VehicleDescrCrew.extendAffectedTankman (Runtime class dictionary)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_METHOD → items.VehicleDescrCrew.VehicleDescrCrew.extendSkillProcessor (Runtime class dictionary)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_METHOD → items.VehicleDescrCrew.VehicleDescrCrew.isCrewActive (Runtime class dictionary)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_METHOD → items.VehicleDescrCrew.VehicleDescrCrew.modifySkillProcessors (Runtime class dictionary)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_METHOD → items.VehicleDescrCrew.VehicleDescrCrew.onCollectFactors (Runtime class dictionary)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_METHOD → items.VehicleDescrCrew.VehicleDescrCrew.onCollectShotDispersionFactors (Runtime class dictionary)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_METHOD → items.VehicleDescrCrew.VehicleDescrCrew.recalculateSkills (Runtime class dictionary)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_METHOD → items.VehicleDescrCrew.VehicleDescrCrew.recomputeSkill (Runtime class dictionary)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_METHOD → items.VehicleDescrCrew.VehicleDescrCrew.saveLastUsedPerkLevel (Runtime class dictionary)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_PROPERTY → items.VehicleDescrCrew.VehicleDescrCrew._factorsDirty (Runtime property descriptor)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_PROPERTY → items.VehicleDescrCrew.VehicleDescrCrew.camouflageFactor (Runtime property descriptor)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_PROPERTY → items.VehicleDescrCrew.VehicleDescrCrew.skills (Runtime property descriptor)
- items.VehicleDescrCrew.VehicleDescrCrew — DECLARES_PROPERTY → items.VehicleDescrCrew.VehicleDescrCrew.useCachedLevelIncrease (Runtime property descriptor)
- items.VehicleDescrCrew.VehicleDescrCrew — INHERITS → __builtin__.object (Runtime class __bases__)
- items.VehicleDescrCrew — IMPORTS → items.perks (Runtime module namespace reference)
- items.VehicleDescrCrew — IMPORTS → items.tankmen (Runtime module namespace reference)
- items.VehicleDescrCrew — IMPORTS → items.vehicles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:51Z | runtime_introspection | Read-only REPL inventory: 85 symbols and 81 relationships.
