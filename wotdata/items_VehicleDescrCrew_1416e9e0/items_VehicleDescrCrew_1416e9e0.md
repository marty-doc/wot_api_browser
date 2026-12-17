# items.VehicleDescrCrew runtime API

- Module: items.VehicleDescrCrew
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:58:43Z
- Symbols: 85
- Resources: 0

## Runtime symbols

### items.VehicleDescrCrew

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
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
  "attribute_count": 9, 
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
  "owner_class": "items.VehicleDescrCrew.CombinedCrewSkill", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/combined_crew_skill.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 0, 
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

### items.VehicleDescrCrew.GroupSkillProcessorArgs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "attribute_count": 3, 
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

### items.VehicleDescrCrew.LOG_DEBUG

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

### items.VehicleDescrCrew.LOG_ERROR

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

### items.VehicleDescrCrew.List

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

### items.VehicleDescrCrew.PerkData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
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

### items.VehicleDescrCrew.SkillEquipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "owner_class": "items.VehicleDescrCrew.SkillEquipment", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 1839, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.SkillEquipment.updateCrewSkill

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.SkillEquipment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 1844, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.SkillProcessorArgs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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
  "owner_class": "items.VehicleDescrCrew.SkillProcessorArgs", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 5240, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.SkillProcessorArgs.isBoosterApplicable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.SkillProcessorArgs", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 5237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.SkillProcessorArgs.isSkillActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.SkillProcessorArgs", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 5234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.SoftException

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

### items.VehicleDescrCrew.Tuple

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

### items.VehicleDescrCrew.VehicleDescrCrew

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 54, 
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
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/VehicleDescrCrew.py", 
    "first_line": 918, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.VehicleDescrCrew._VehicleDescrCrew__getVehicleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/VehicleDescrCrew.py", 
    "first_line": 925, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.VehicleDescrCrew._addDuplicateRoles

- Kind: method
- Signature: (self, skillConfig, tm_skills, tm_perks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "skillConfig", 
      "tm_skills", 
      "tm_perks"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/VehicleDescrCrew.py", 
    "first_line": 753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.VehicleDescrCrew._addSkillEquipmentRoles

- Kind: method
- Signature: (self, vehicleDescr, tmanIdxInCrew, tmanRoles, tmanDescr, skillConfig, skillBoosters, tm_skills, tm_perks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "vehicleDescr", 
      "tmanIdxInCrew", 
      "tmanRoles", 
      "tmanDescr", 
      "skillConfig", 
      "skillBoosters", 
      "tm_skills", 
      "tm_perks"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/items/VehicleDescrCrew.py", 
    "first_line": 769, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.VehicleDescrCrew._addTankmanSkillRoles

- Kind: method
- Signature: (self, tmanIdxInCrew, tmanRoles, tmanDescr, skillConfig, activeSkills, tm_skills, tm_perks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "tmanIdxInCrew", 
      "tmanRoles", 
      "tmanDescr", 
      "skillConfig", 
      "activeSkills", 
      "tm_skills", 
      "tm_perks"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/VehicleDescrCrew.py", 
    "first_line": 736, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.VehicleDescrCrew._buildFactors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/VehicleDescrCrew.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.VehicleDescrCrew._calcLeverIncreaseForNonCommander

- Kind: method
- Signature: (self, commonLevelIncrease)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "commonLevelIncrease"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/VehicleDescrCrew.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.VehicleDescrCrew._calculateLevelIncreaseByBrotherhood

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/VehicleDescrCrew.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.VehicleDescrCrew._calculateSkillEfficiencies

- Kind: method
- Signature: (self, commonLevelIncrease, nonCommanderLevelIncrease)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "commonLevelIncrease", 
      "nonCommanderLevelIncrease"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/items/VehicleDescrCrew.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.VehicleDescrCrew._calculateTutorAddition

- Kind: method
- Signature: (self, commonLevelIncrease)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "commonLevelIncrease"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/VehicleDescrCrew.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.VehicleDescrCrew._computeSummSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "skillData", 
      "nonCommanderLevelIncrease", 
      "commanderLevelIncrease", 
      "isUseSE"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0.0", 
      "0.0", 
      "False"
    ], 
    "filename": "scripts/common/items/VehicleDescrCrew.py", 
    "first_line": 824, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.VehicleDescrCrew._crewComp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/VehicleDescrCrew.py", 
    "first_line": 853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "skillData", 
      "skillName"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/VehicleDescrCrew.py", 
    "first_line": 550, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.VehicleDescrCrew._getCrewForSkillBooster

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/VehicleDescrCrew.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.VehicleDescrCrew._getEquipmentIdsFromAmmoIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/VehicleDescrCrew.py", 
    "first_line": 626, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.VehicleDescrCrew._getSkillEquipmentForVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/VehicleDescrCrew.py", 
    "first_line": 640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.VehicleDescrCrew._getSkillsEfficiencyByCrewIdx

- Kind: method
- Signature: (self, crewIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "crewIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/VehicleDescrCrew.py", 
    "first_line": 615, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.VehicleDescrCrew._hasActiveTankmanForBooster

- Kind: method
- Signature: (self, skillData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillData"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/items/VehicleDescrCrew.py", 
    "first_line": 447, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.VehicleDescrCrew._isPerkActive

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/VehicleDescrCrew.py", 
    "first_line": 608, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.VehicleDescrCrew._processSkills

- Kind: method
- Signature: (self, skillEfficiencies, commonLevelIncrease, nonCommanderLevelIncrease)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "skillEfficiencies", 
      "commonLevelIncrease", 
      "nonCommanderLevelIncrease"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/VehicleDescrCrew.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.VehicleDescrCrew._process_commander_eagleEye

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "a"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/VehicleDescrCrew.py", 
    "first_line": 525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.VehicleDescrCrew._process_perk

- Kind: method
- Signature: (self, a, argName, factorName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "a", 
      "argName", 
      "factorName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/VehicleDescrCrew.py", 
    "first_line": 535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.VehicleDescrCrew._process_radioman_finder

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "a"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/VehicleDescrCrew.py", 
    "first_line": 530, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.VehicleDescrCrew._setFactor

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/VehicleDescrCrew.py", 
    "first_line": 620, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.VehicleDescrCrew._updateCamouflageFactors

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "a"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/VehicleDescrCrew.py", 
    "first_line": 517, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.VehicleDescrCrew._updateCommanderFactors

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "a"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/VehicleDescrCrew.py", 
    "first_line": 452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.VehicleDescrCrew._updateCommanderTutorNotifications

- Kind: method
- Signature: (self, tutorAddition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tutorAddition"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/VehicleDescrCrew.py", 
    "first_line": 850, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.VehicleDescrCrew._updateDriverFactors

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "a"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/VehicleDescrCrew.py", 
    "first_line": 471, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.VehicleDescrCrew._updateGunnerFactors

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "a"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/VehicleDescrCrew.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.VehicleDescrCrew._updateLoaderFactors

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "a"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/VehicleDescrCrew.py", 
    "first_line": 484, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.VehicleDescrCrew._updateRadiomanFactors

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "a"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/VehicleDescrCrew.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.VehicleDescrCrew._updateRepairFactors

- Kind: method
- Signature: (self, a)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "a"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/VehicleDescrCrew.py", 
    "first_line": 509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.VehicleDescrCrew._validateAndComputeCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/items/VehicleDescrCrew.py", 
    "first_line": 661, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.VehicleDescrCrew.boostSkillBy

- Kind: method
- Signature: (self, equipment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "equipment"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/VehicleDescrCrew.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.VehicleDescrCrew.callSkillProcessor

- Kind: method
- Signature: (self, skillName, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillName"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/common/items/VehicleDescrCrew.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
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
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "equipment"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/VehicleDescrCrew.py", 
    "first_line": 802, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.VehicleDescrCrew.collectDefaultCrewData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/VehicleDescrCrew.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.VehicleDescrCrew.contractSkillProcessor

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/VehicleDescrCrew.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.VehicleDescrCrew.discardSkillBoostBy

- Kind: method
- Signature: (self, equipment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "equipment"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/VehicleDescrCrew.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.VehicleDescrCrew.extendAffectedCrew

- Kind: method
- Signature: (indexLevels, affectedCrew)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "indexLevels", 
      "affectedCrew"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/VehicleDescrCrew.py", 
    "first_line": 796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.VehicleDescrCrew.extendAffectedTankman

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "indexLevels", 
      "tmanIdxInCrew", 
      "level"
    ], 
    "code_flags": 24579, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/VehicleDescrCrew.py", 
    "first_line": 790, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.VehicleDescrCrew.extendSkillProcessor

- Kind: method
- Signature: (self, skillName, skillData, skillProcessor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "skillName", 
      "skillData", 
      "skillProcessor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/VehicleDescrCrew.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.VehicleDescrCrew.isCrewActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/VehicleDescrCrew.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.VehicleDescrCrew.modifySkillProcessors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/VehicleDescrCrew.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.VehicleDescrCrew.onCollectFactors

- Kind: method
- Signature: (self, factors)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "factors"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/items/VehicleDescrCrew.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.VehicleDescrCrew.onCollectShotDispersionFactors

- Kind: method
- Signature: (self, factors)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "factors"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/VehicleDescrCrew.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.VehicleDescrCrew.recalculateSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/VehicleDescrCrew.py", 
    "first_line": 933, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.VehicleDescrCrew.recomputeSkill

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/VehicleDescrCrew.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.VehicleDescrCrew.saveLastUsedPerkLevel

- Kind: method
- Signature: (self, perkID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.VehicleDescrCrew.VehicleDescrCrew", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "perkID", 
      "level"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/VehicleDescrCrew.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "a", 
      "b", 
      "rel_tol", 
      "abs_tol"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "1e-09", 
      "0.0"
    ], 
    "filename": "scripts/common/items/utils.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.old_div

- Kind: function
- Signature: (a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "a", 
      "b"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 668, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.round_py2_style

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
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.VehicleDescrCrew.viewitems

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

- 2026-12-17T12:58:43Z | runtime_introspection | Read-only REPL inventory: 85 symbols and 81 relationships.
