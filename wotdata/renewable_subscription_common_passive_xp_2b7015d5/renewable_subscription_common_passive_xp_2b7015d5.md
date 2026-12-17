# renewable_subscription_common.passive_xp runtime API

- Module: renewable_subscription_common.passive_xp
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:43Z
- Symbols: 104
- Resources: 0

## Runtime symbols

### renewable_subscription_common.passive_xp

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CrewSlotValidationResult", 
    "CrewValidator", 
    "FORBIDDEN_TAGS", 
    "TankmanDescr", 
    "VEHICLE_CLASS_TAGS", 
    "VEHICLE_NO_CREW_TRANSFER_PENALTY_TAG", 
    "ValidationResult", 
    "_Tank", 
    "absolute_import", 
    "isTagsSetOk", 
    "tankmen", 
    "typing", 
    "vehicles"
  ]
}

### renewable_subscription_common.passive_xp.CrewSlotValidationResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### renewable_subscription_common.passive_xp.CrewValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_isTankmanOk", 
    "validateCrew", 
    "validateCrewSlot"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### renewable_subscription_common.passive_xp.CrewValidator._isTankmanOk

- Kind: method
- Signature: (self, tmanDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.CrewValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tmanDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/passive_xp.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.passive_xp.CrewValidator.validateCrew

- Kind: method
- Signature: (self, crew)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.CrewValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "crew"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/passive_xp.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.passive_xp.CrewValidator.validateCrewSlot

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.CrewValidator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/passive_xp.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.passive_xp.TankmanDescr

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

### renewable_subscription_common.passive_xp.TankmanDescr._TankmanDescr__findAffordableLevel

- Kind: method
- Signature: (self, currentLevel, skillNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr._TankmanDescr__initBonusSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr._TankmanDescr__initFromCompactDescr

- Kind: method
- Signature: (self, compactDescr, battleOnly)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr._TankmanDescr__levelUpLastSkill

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr._TankmanDescr__paramsOnVehicle

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr._TankmanDescr__readSkills

- Kind: method
- Signature: (self, cd, numSkills)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr._updateRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.addSkill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.addXP

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.bonusSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

### renewable_subscription_common.passive_xp.TankmanDescr.bonusSkillsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

### renewable_subscription_common.passive_xp.TankmanDescr.checkCrewRestrictionsByVehicleTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.checkRestrictionsByVehicleTags

- Kind: method
- Signature: (self, restrictionType, errorMessage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.checkSkillsRestrictionsByVehicleTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.dropIrrelevantSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.dropSkill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.dropSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.earnedSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

### renewable_subscription_common.passive_xp.TankmanDescr.earnedSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

### renewable_subscription_common.passive_xp.TankmanDescr.freeSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

### renewable_subscription_common.passive_xp.TankmanDescr.freeXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

### renewable_subscription_common.passive_xp.TankmanDescr.getActiveBonusSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.getActiveSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.getActiveSkillsMask

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.getBattleXpGainFactor

- Kind: method
- Signature: (self, vehicleType, commanderTutorXpBonusFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.getBonusSkillsForRole

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.getFullSkillsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.getNewBonusSkillsCount

- Kind: method
- Signature: (self, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.getNewSkillsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.getPassport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.getPossibleBonusSkills

- Kind: method
- Signature: (self, bonusRoles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.getResidualXpForNextSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.getRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.getRoleBonusSkills

- Kind: method
- Signature: (self, activeRoles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.getSkillLevelFromXp

- Kind: method
- Signature: (skillsNum, availableXp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.getSkillsCountFromXp

- Kind: method
- Signature: (availableXp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.getSkillsMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.getTotalSkillsProgress

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.getTotalSkillsProgressPercent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.getXpCostForSkillsLevels

- Kind: method
- Signature: (lastSkillLevel, lastSkillSeqNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.gid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

### renewable_subscription_common.passive_xp.TankmanDescr.group

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

### renewable_subscription_common.passive_xp.TankmanDescr.hasMaxEfficiency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.hasSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.irrelevantSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

### renewable_subscription_common.passive_xp.TankmanDescr.isFreeDropSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.isFreeSkillCompletionRequiped

- Kind: method
- Signature: (self, curUtilization)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.isMaxSkillXp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.isMaxedXp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.isOwnVehicleOrPremium

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.isRestorable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

### renewable_subscription_common.passive_xp.TankmanDescr.kpi

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

### renewable_subscription_common.passive_xp.TankmanDescr.lastSkillLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

### renewable_subscription_common.passive_xp.TankmanDescr.lastSkillNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

### renewable_subscription_common.passive_xp.TankmanDescr.lastSkillSeqNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

### renewable_subscription_common.passive_xp.TankmanDescr.levelUpXpCost

- Kind: method
- Signature: (fromSkillLevel, skillSeqNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.makeCompactDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.maxSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

### renewable_subscription_common.passive_xp.TankmanDescr.nativeRoles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

### renewable_subscription_common.passive_xp.TankmanDescr.needEfficiencyXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

### renewable_subscription_common.passive_xp.TankmanDescr.needXpForMaxSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

### renewable_subscription_common.passive_xp.TankmanDescr.needXpForVeteran

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

### renewable_subscription_common.passive_xp.TankmanDescr.newFreeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

### renewable_subscription_common.passive_xp.TankmanDescr.replaceFreeSkill

- Kind: method
- Signature: (self, oldSkillName, newSkillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.replacePassport

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.respecialize

- Kind: method
- Signature: (self, newVehicleTypeID, newSkillsEfficiency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.roleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

### renewable_subscription_common.passive_xp.TankmanDescr.roleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

### renewable_subscription_common.passive_xp.TankmanDescr.selectedBonusSkillsCount

- Kind: method
- Signature: (self, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.selectedFreeSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

### renewable_subscription_common.passive_xp.TankmanDescr.selectedFreeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

### renewable_subscription_common.passive_xp.TankmanDescr.selectedSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

### renewable_subscription_common.passive_xp.TankmanDescr.selectedSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

### renewable_subscription_common.passive_xp.TankmanDescr.skillLevel

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.skillLevels

- Kind: method
- Signature: (self, activeRoles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.skillUpXpCost

- Kind: method
- Signature: (lastSkillSeqNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.skills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

### renewable_subscription_common.passive_xp.TankmanDescr.skillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

### renewable_subscription_common.passive_xp.TankmanDescr.totalBonusSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

### renewable_subscription_common.passive_xp.TankmanDescr.totalMajorSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

### renewable_subscription_common.passive_xp.TankmanDescr.totalXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.truncateXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.validatePassport

- Kind: method
- Signature: (self, isPremium, isFemale, fnGroupID, firstNameID, lnGroupID, lastNameID, iGroupID, iconID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.validateSkill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.validateSkillEquipment

- Kind: method
- Signature: (self, vehDescr, idxInCrew, equipment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.validateSkillUtilization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr", 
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

### renewable_subscription_common.passive_xp.TankmanDescr.vehicleTypeCompDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp.TankmanDescr"
}

### renewable_subscription_common.passive_xp.VEHICLE_NO_CREW_TRANSFER_PENALTY_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### renewable_subscription_common.passive_xp.ValidationResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ERRORS", 
    "appendError"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### renewable_subscription_common.passive_xp.ValidationResult.appendError

- Kind: method
- Signature: (self, error)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp.ValidationResult", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "error"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/passive_xp.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.passive_xp._Tank

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "hasNoCrewTransferPenalty", 
    "isPremium", 
    "isSameClass", 
    "nation"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### renewable_subscription_common.passive_xp._Tank.hasNoCrewTransferPenalty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp._Tank"
}

### renewable_subscription_common.passive_xp._Tank.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp._Tank"
}

### renewable_subscription_common.passive_xp._Tank.isSameClass

- Kind: method
- Signature: (self, tank)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "renewable_subscription_common.passive_xp._Tank", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tank"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/passive_xp.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### renewable_subscription_common.passive_xp._Tank.nation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "renewable_subscription_common.passive_xp._Tank"
}

### renewable_subscription_common.passive_xp.isTagsSetOk

- Kind: function
- Signature: (tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/renewable_subscription_common/passive_xp.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- renewable_subscription_common.passive_xp.CrewSlotValidationResult — INHERITS → __builtin__.object (Runtime class __bases__)
- renewable_subscription_common.passive_xp.CrewValidator — DECLARES_METHOD → renewable_subscription_common.passive_xp.CrewValidator._isTankmanOk (Runtime class dictionary)
- renewable_subscription_common.passive_xp.CrewValidator — DECLARES_METHOD → renewable_subscription_common.passive_xp.CrewValidator.validateCrew (Runtime class dictionary)
- renewable_subscription_common.passive_xp.CrewValidator — DECLARES_METHOD → renewable_subscription_common.passive_xp.CrewValidator.validateCrewSlot (Runtime class dictionary)
- renewable_subscription_common.passive_xp.CrewValidator — INHERITS → __builtin__.object (Runtime class __bases__)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr._TankmanDescr__findAffordableLevel (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr._TankmanDescr__initBonusSkillLevels (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr._TankmanDescr__initFromCompactDescr (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr._TankmanDescr__levelUpLastSkill (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr._TankmanDescr__paramsOnVehicle (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr._TankmanDescr__readSkills (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr._updateRank (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.addSkill (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.addXP (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.checkCrewRestrictionsByVehicleTags (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.checkRestrictionsByVehicleTags (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.checkSkillsRestrictionsByVehicleTags (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.dropIrrelevantSkills (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.dropSkill (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.dropSkills (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.getActiveBonusSkills (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.getActiveSkills (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.getActiveSkillsMask (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.getBattleXpGainFactor (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.getBonusSkillsForRole (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.getFullSkillsCount (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.getNewBonusSkillsCount (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.getNewSkillsCount (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.getPassport (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.getPossibleBonusSkills (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.getResidualXpForNextSkillLevel (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.getRestrictions (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.getRoleBonusSkills (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.getSkillLevelFromXp (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.getSkillsCountFromXp (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.getSkillsMask (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.getTotalSkillsProgress (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.getTotalSkillsProgressPercent (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.getXpCostForSkillsLevels (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.hasMaxEfficiency (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.hasSkills (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.isFreeDropSkills (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.isFreeSkillCompletionRequiped (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.isMaxSkillXp (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.isMaxedXp (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.isOwnVehicleOrPremium (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.isRestorable (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.levelUpXpCost (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.makeCompactDescr (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.replaceFreeSkill (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.replacePassport (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.respecialize (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.selectedBonusSkillsCount (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.skillLevel (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.skillLevels (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.skillUpXpCost (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.totalXP (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.truncateXP (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.validatePassport (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.validateSkill (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.validateSkillEquipment (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_METHOD → renewable_subscription_common.passive_xp.TankmanDescr.validateSkillUtilization (Runtime class dictionary)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_PROPERTY → renewable_subscription_common.passive_xp.TankmanDescr.bonusSkills (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_PROPERTY → renewable_subscription_common.passive_xp.TankmanDescr.bonusSkillsLevels (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_PROPERTY → renewable_subscription_common.passive_xp.TankmanDescr.earnedSkills (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_PROPERTY → renewable_subscription_common.passive_xp.TankmanDescr.earnedSkillsCount (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_PROPERTY → renewable_subscription_common.passive_xp.TankmanDescr.freeSkills (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_PROPERTY → renewable_subscription_common.passive_xp.TankmanDescr.freeXP (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_PROPERTY → renewable_subscription_common.passive_xp.TankmanDescr.gid (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_PROPERTY → renewable_subscription_common.passive_xp.TankmanDescr.group (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_PROPERTY → renewable_subscription_common.passive_xp.TankmanDescr.irrelevantSkills (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_PROPERTY → renewable_subscription_common.passive_xp.TankmanDescr.isUnique (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_PROPERTY → renewable_subscription_common.passive_xp.TankmanDescr.kpi (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_PROPERTY → renewable_subscription_common.passive_xp.TankmanDescr.lastSkillLevel (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_PROPERTY → renewable_subscription_common.passive_xp.TankmanDescr.lastSkillNumber (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_PROPERTY → renewable_subscription_common.passive_xp.TankmanDescr.lastSkillSeqNumber (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_PROPERTY → renewable_subscription_common.passive_xp.TankmanDescr.maxSkillsCount (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_PROPERTY → renewable_subscription_common.passive_xp.TankmanDescr.nativeRoles (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_PROPERTY → renewable_subscription_common.passive_xp.TankmanDescr.needEfficiencyXP (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_PROPERTY → renewable_subscription_common.passive_xp.TankmanDescr.needXpForMaxSkills (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_PROPERTY → renewable_subscription_common.passive_xp.TankmanDescr.needXpForVeteran (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_PROPERTY → renewable_subscription_common.passive_xp.TankmanDescr.newFreeSkillsCount (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_PROPERTY → renewable_subscription_common.passive_xp.TankmanDescr.roleID (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_PROPERTY → renewable_subscription_common.passive_xp.TankmanDescr.roleLevel (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_PROPERTY → renewable_subscription_common.passive_xp.TankmanDescr.selectedFreeSkills (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_PROPERTY → renewable_subscription_common.passive_xp.TankmanDescr.selectedFreeSkillsCount (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_PROPERTY → renewable_subscription_common.passive_xp.TankmanDescr.selectedSkills (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_PROPERTY → renewable_subscription_common.passive_xp.TankmanDescr.selectedSkillsCount (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_PROPERTY → renewable_subscription_common.passive_xp.TankmanDescr.skills (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_PROPERTY → renewable_subscription_common.passive_xp.TankmanDescr.skillsEfficiency (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_PROPERTY → renewable_subscription_common.passive_xp.TankmanDescr.totalBonusSkills (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_PROPERTY → renewable_subscription_common.passive_xp.TankmanDescr.totalMajorSkills (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr — DECLARES_PROPERTY → renewable_subscription_common.passive_xp.TankmanDescr.vehicleTypeCompDescr (Runtime property descriptor)
- renewable_subscription_common.passive_xp.TankmanDescr — INHERITS → __builtin__.object (Runtime class __bases__)
- renewable_subscription_common.passive_xp.ValidationResult — DECLARES_METHOD → renewable_subscription_common.passive_xp.ValidationResult.appendError (Runtime class dictionary)
- renewable_subscription_common.passive_xp.ValidationResult — INHERITS → __builtin__.object (Runtime class __bases__)
- renewable_subscription_common.passive_xp._Tank — DECLARES_METHOD → renewable_subscription_common.passive_xp._Tank.isSameClass (Runtime class dictionary)
- renewable_subscription_common.passive_xp._Tank — DECLARES_PROPERTY → renewable_subscription_common.passive_xp._Tank.hasNoCrewTransferPenalty (Runtime property descriptor)
- renewable_subscription_common.passive_xp._Tank — DECLARES_PROPERTY → renewable_subscription_common.passive_xp._Tank.isPremium (Runtime property descriptor)
- renewable_subscription_common.passive_xp._Tank — DECLARES_PROPERTY → renewable_subscription_common.passive_xp._Tank.nation (Runtime property descriptor)
- renewable_subscription_common.passive_xp._Tank — INHERITS → __builtin__.object (Runtime class __bases__)
- renewable_subscription_common.passive_xp — IMPORTS → items.tankmen (Runtime module namespace reference)
- renewable_subscription_common.passive_xp — IMPORTS → items.vehicles (Runtime module namespace reference)
- renewable_subscription_common.passive_xp — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:43Z | runtime_introspection | Read-only REPL inventory: 104 symbols and 104 relationships.
