# gui.impl.lobby.crew.crew_helpers.tankman_helpers runtime API

- Module: gui.impl.lobby.crew.crew_helpers.tankman_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:52Z
- Symbols: 105
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.crew_helpers.tankman_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BigWorld", 
    "GRACE_PERIOD_RESET_PERK", 
    "IItemsCache", 
    "TankmanDescr", 
    "dependency", 
    "getBethsSlotsCount", 
    "getFinalRetrainCost", 
    "getPerksResetGracePeriod", 
    "getPriceDiscountMassRetrain", 
    "getRetrainCost", 
    "isPremiumRetrainWarning", 
    "time"
  ]
}

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.GRACE_PERIOD_RESET_PERK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache"
}

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache"
}

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache"
}

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr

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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr._TankmanDescr__findAffordableLevel

- Kind: method
- Signature: (self, currentLevel, skillNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr._TankmanDescr__initBonusSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr._TankmanDescr__initFromCompactDescr

- Kind: method
- Signature: (self, compactDescr, battleOnly)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr._TankmanDescr__levelUpLastSkill

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr._TankmanDescr__paramsOnVehicle

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr._TankmanDescr__readSkills

- Kind: method
- Signature: (self, cd, numSkills)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr._updateRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.addSkill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.addXP

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.bonusSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.bonusSkillsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.checkCrewRestrictionsByVehicleTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.checkRestrictionsByVehicleTags

- Kind: method
- Signature: (self, restrictionType, errorMessage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.checkSkillsRestrictionsByVehicleTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.dropIrrelevantSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.dropSkill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.dropSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.earnedSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.earnedSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.freeSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.freeXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getActiveBonusSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getActiveSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getActiveSkillsMask

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getBattleXpGainFactor

- Kind: method
- Signature: (self, vehicleType, commanderTutorXpBonusFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getBonusSkillsForRole

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getFullSkillsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getNewBonusSkillsCount

- Kind: method
- Signature: (self, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getNewSkillsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getPassport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getPossibleBonusSkills

- Kind: method
- Signature: (self, bonusRoles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getResidualXpForNextSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getRoleBonusSkills

- Kind: method
- Signature: (self, activeRoles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getSkillLevelFromXp

- Kind: method
- Signature: (skillsNum, availableXp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getSkillsCountFromXp

- Kind: method
- Signature: (availableXp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getSkillsMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getTotalSkillsProgress

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getTotalSkillsProgressPercent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getXpCostForSkillsLevels

- Kind: method
- Signature: (lastSkillLevel, lastSkillSeqNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.gid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.group

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.hasMaxEfficiency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.hasSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.irrelevantSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.isFreeDropSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.isFreeSkillCompletionRequiped

- Kind: method
- Signature: (self, curUtilization)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.isMaxSkillXp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.isMaxedXp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.isOwnVehicleOrPremium

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.isRestorable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.kpi

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.lastSkillLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.lastSkillNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.lastSkillSeqNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.levelUpXpCost

- Kind: method
- Signature: (fromSkillLevel, skillSeqNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.makeCompactDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.maxSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.nativeRoles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.needEfficiencyXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.needXpForMaxSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.needXpForVeteran

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.newFreeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.replaceFreeSkill

- Kind: method
- Signature: (self, oldSkillName, newSkillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.replacePassport

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.respecialize

- Kind: method
- Signature: (self, newVehicleTypeID, newSkillsEfficiency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.roleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.roleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.selectedBonusSkillsCount

- Kind: method
- Signature: (self, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.selectedFreeSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.selectedFreeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.selectedSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.selectedSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.skillLevel

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.skillLevels

- Kind: method
- Signature: (self, activeRoles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.skillUpXpCost

- Kind: method
- Signature: (lastSkillSeqNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.skills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.skillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.totalBonusSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.totalMajorSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.totalXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.truncateXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.validatePassport

- Kind: method
- Signature: (self, isPremium, isFemale, fnGroupID, firstNameID, lnGroupID, lastNameID, iGroupID, iconID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.validateSkill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.validateSkillEquipment

- Kind: method
- Signature: (self, vehDescr, idxInCrew, equipment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.validateSkillUtilization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr", 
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

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.vehicleTypeCompDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr"
}

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.getBethsSlotsCount

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.getFinalRetrainCost

- Kind: function
- Signature: (tmanDescr, cost)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "tmanDescr", 
      "cost"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/helpers_common.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.getPerksResetGracePeriod

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/tankman_helpers.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.getPriceDiscountMassRetrain

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.getRetrainCost

- Kind: function
- Signature: (tankmanCost, opts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "tankmanCost", 
      "opts"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/helpers_common.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.tankman_helpers.isPremiumRetrainWarning

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr._TankmanDescr__findAffordableLevel (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr._TankmanDescr__initBonusSkillLevels (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr._TankmanDescr__initFromCompactDescr (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr._TankmanDescr__levelUpLastSkill (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr._TankmanDescr__paramsOnVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr._TankmanDescr__readSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr._updateRank (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.addSkill (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.addXP (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.checkCrewRestrictionsByVehicleTags (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.checkRestrictionsByVehicleTags (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.checkSkillsRestrictionsByVehicleTags (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.dropIrrelevantSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.dropSkill (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.dropSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getActiveBonusSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getActiveSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getActiveSkillsMask (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getBattleXpGainFactor (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getBonusSkillsForRole (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getFullSkillsCount (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getNewBonusSkillsCount (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getNewSkillsCount (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getPassport (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getPossibleBonusSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getResidualXpForNextSkillLevel (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getRestrictions (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getRoleBonusSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getSkillLevelFromXp (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getSkillsCountFromXp (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getSkillsMask (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getTotalSkillsProgress (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getTotalSkillsProgressPercent (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.getXpCostForSkillsLevels (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.hasMaxEfficiency (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.hasSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.isFreeDropSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.isFreeSkillCompletionRequiped (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.isMaxSkillXp (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.isMaxedXp (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.isOwnVehicleOrPremium (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.isRestorable (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.levelUpXpCost (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.makeCompactDescr (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.replaceFreeSkill (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.replacePassport (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.respecialize (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.selectedBonusSkillsCount (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.skillLevel (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.skillLevels (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.skillUpXpCost (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.totalXP (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.truncateXP (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.validatePassport (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.validateSkill (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.validateSkillEquipment (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.validateSkillUtilization (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.bonusSkills (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.bonusSkillsLevels (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.earnedSkills (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.earnedSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.freeSkills (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.freeXP (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.gid (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.group (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.irrelevantSkills (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.isUnique (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.kpi (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.lastSkillLevel (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.lastSkillNumber (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.lastSkillSeqNumber (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.maxSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.nativeRoles (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.needEfficiencyXP (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.needXpForMaxSkills (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.needXpForVeteran (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.newFreeSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.roleID (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.roleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.selectedFreeSkills (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.selectedFreeSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.selectedSkills (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.selectedSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.skills (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.skillsEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.totalBonusSkills (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.totalMajorSkills (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr.vehicleTypeCompDescr (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers.TankmanDescr — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.crew.crew_helpers.tankman_helpers — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:19:52Z | runtime_introspection | Read-only REPL inventory: 105 symbols and 100 relationships.
