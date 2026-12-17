# gui.impl.lobby.crew.crew_helpers.skill_helpers runtime API

- Module: gui.impl.lobby.crew.crew_helpers.skill_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:50Z
- Symbols: 141
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.crew_helpers.skill_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "COMMON_SKILLS", 
    "CrewConstants", 
    "EMPTY_STRING", 
    "MAX_SKILLS_EFFICIENCY", 
    "MAX_SKILLS_EFFICIENCY_XP", 
    "MAX_SKILL_LEVEL", 
    "NPS", 
    "ROLES_BY_SKILLS", 
    "SKILLS_BY_ROLES", 
    "SkillLvlFormatter", 
    "Tankman", 
    "Tuple", 
    "copy", 
    "formatDescription", 
    "g_skillPackers", 
    "generateCompactDescr", 
    "getMaxSkillsEffAndLikeOwnVehTman", 
    "getRoleBySkillName", 
    "getSkillDescrArgs", 
    "getSkillDescription", 
    "getSkillParams", 
    "getSkillsLevelsForXp", 
    "getTmanNewSkillCount", 
    "getTmanWithSkill", 
    "getVehicleWithSkilledTman", 
    "isTankmanSkillIrrelevant", 
    "packBase", 
    "perks_constants", 
    "quickEarnCrewSkills", 
    "quickEarnTmanSkills", 
    "sortCrew", 
    "tankmen"
  ]
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.CrewConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "DONT_SHOW_LEVEL", 
    "MAX_BONUS_SKILLS_AMOUNT", 
    "MAX_FULL_SKILLS_FOR_DISCOUNT", 
    "MAX_MAJOR_SKILLS_AMOUNT", 
    "NEW_SKILL", 
    "NO_TANKMAN", 
    "SKILL_EFFICIENCY_MAX_LEVEL", 
    "SKILL_EFFICIENCY_UNTRAINED", 
    "SKILL_MAX_LEVEL", 
    "SKILL_MIN_LEVEL", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.CrewConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.CrewConstants", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/crew_constants.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.EMPTY_STRING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.MAX_SKILLS_EFFICIENCY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.MAX_SKILLS_EFFICIENCY_XP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.MAX_SKILL_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.NPS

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

### gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "MAX_FRACTION", 
    "MIN_FRACTION", 
    "NDIG", 
    "_SkillLvlFormatter__lvlCost", 
    "_SkillLvlFormatter__residual", 
    "_SkillLvlFormatter__skillLvl", 
    "_cmp", 
    "formatLvl", 
    "formattedSkillLvl", 
    "intSkillLvl", 
    "isSkillLvl", 
    "lvlCostXp", 
    "makeRealLvl", 
    "realSkillLvl", 
    "residualXp", 
    "roundLvl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter._cmp

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/skill_formatters.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter.formatLvl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/skill_formatters.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter.formattedSkillLvl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter.intSkillLvl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter.isSkillLvl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter.lvlCostXp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter.makeRealLvl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/skill_formatters.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter.realSkillLvl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter.residualXp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter.roundLvl

- Kind: method
- Signature: (realNumber, ndig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "realNumber", 
      "ndig"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/skill_formatters.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 128, 
  "attribute_names": [
    "NO_VEHICLE_INV_ID", 
    "ROLES", 
    "TANKMEN_ROLES_ORDER", 
    "_NON_COMMANDER_SKILLS", 
    "_Tankman__brotherhoodMarkedAsActive", 
    "_Tankman__descriptor", 
    "_Tankman__packSkill", 
    "_bonusSkills", 
    "_buildSkills", 
    "_buildSkillsMap", 
    "_combinedRoles", 
    "_comparator", 
    "_compare", 
    "_dismissedAt", 
    "_equippedSkinID", 
    "_invID", 
    "_isDismissed", 
    "_itemTypeID", 
    "_itemTypeName", 
    "_itemsCache", 
    "_nationID", 
    "_skills", 
    "_skillsMap", 
    "_skinID", 
    "_vehicleBonuses", 
    "_vehicleDescr", 
    "_vehicleInvID", 
    "_vehicleNativeDescr", 
    "_vehicleSlotIdx", 
    "allSkillsLearned", 
    "availableSkills", 
    "bigIconDynAccessorWithSkin", 
    "bonusRoles", 
    "bonusSkills", 
    "bonusSkillsCount", 
    "bonusSkillsCountByRole", 
    "bonusSkillsLevels", 
    "bonusSlotsLevels", 
    "brotherhoodIsActive", 
    "buildBonusSkills", 
    "canHaveBoosterBonus", 
    "canLearnSkills", 
    "canUseSkillsInCurrentVehicle", 
    "combinedRoles", 
    "crewLevelIncrease", 
    "currentVehicleSkillsEfficiency", 
    "descriptor", 
    "dismissedAt", 
    "earnedSkills", 
    "earnedSkillsCount", 
    "efficiencyRoleLevel", 
    "extensionLessIcon", 
    "extensionLessIconRank", 
    "firstUserName", 
    "freeSkills", 
    "freeSkillsCount", 
    "freeSkillsNames", 
    "fullUserName", 
    "getDescription", 
    "getExtensionLessIconWithSkin", 
    "getFullUserNameWithSkin", 
    "getKpi", 
    "getNextLevelXpCost", 
    "getNextSkillXpCost", 
    "getPossibleSkills", 
    "getPossibleSkillsByRole", 
    "getVehicle", 
    "hasLowEfficiencyOnCurrentVehicle", 
    "hasNewSkill", 
    "hasSkillToLearn", 
    "icon", 
    "iconRank", 
    "invID", 
    "isDismissed", 
    "isFemale", 
    "isInNativeTank", 
    "isInPremiumTank", 
    "isInSkin", 
    "isInTank", 
    "isLockedByVehicle", 
    "isMaxCurrentVehicleSkillsEfficiency", 
    "isMaxRoleEfficiency", 
    "isMaxRoleLevel", 
    "isMaxSkillEfficiency", 
    "isRestorable", 
    "isSearchableByName", 
    "isSearchableBySkinName", 
    "isUntrained", 
    "itemTypeID", 
    "itemTypeName", 
    "lastUserName", 
    "loreDescription", 
    "maxSkillsCount", 
    "nationID", 
    "nativeTankRealRoleLevel", 
    "newBonusSkillsCountByRole", 
    "newFreeSkillsCount", 
    "newSkillsCount", 
    "rankUserName", 
    "realRoleLevel", 
    "rebuildSkills", 
    "role", 
    "roleLevel", 
    "roleUserName", 
    "roles", 
    "rolesInNativeVehicle", 
    "selectedFreeSkillsCount", 
    "setBrotherhoodActivity", 
    "setCombinedRoles", 
    "skillAlreadyLearned", 
    "skillIsInProgress", 
    "skillRoles", 
    "skills", 
    "skillsCount", 
    "skillsEfficiency", 
    "skillsEfficiencyXP", 
    "skillsInProgress", 
    "skillsLevels", 
    "skillsMap", 
    "skin", 
    "skinID", 
    "updateBonusesFromVehicle", 
    "vehicleBonuses", 
    "vehicleDescr", 
    "vehicleInvID", 
    "vehicleNativeDescr", 
    "vehicleNativeType", 
    "vehicleSlotIdx"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.GUIItem"
  ]
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman._Tankman__packSkill

- Kind: method
- Signature: (self, skillItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillItem"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 935, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman._buildSkills

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman._buildSkillsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 932, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman._equippedSkinID

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.allSkillsLearned

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 819, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.availableSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "useCombinedRoles"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 639, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.bigIconDynAccessorWithSkin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.bonusRoles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 890, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.bonusSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.bonusSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.bonusSkillsCountByRole

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.bonusSkillsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.bonusSlotsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.brotherhoodIsActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 906, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.buildBonusSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "proxy", 
      "bonusSkillsLevels", 
      "bonusRoles"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.canHaveBoosterBonus

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.canLearnSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.canUseSkillsInCurrentVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.combinedRoles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.crewLevelIncrease

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.currentVehicleSkillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.descriptor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.dismissedAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.earnedSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.earnedSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.efficiencyRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.extensionLessIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.extensionLessIconRank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.firstUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.freeSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.freeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.freeSkillsNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.fullUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.getExtensionLessIconWithSkin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 769, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.getFullUserNameWithSkin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 779, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.getKpi

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.getNextLevelXpCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.getNextSkillXpCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 723, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.getPossibleSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.getPossibleSkillsByRole

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "target"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "<default:gui.shared.gui_items.Tankman.Target>"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 842, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.hasLowEfficiencyOnCurrentVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.hasNewSkill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "useCombinedRoles"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.hasSkillToLearn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 876, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.iconRank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isDismissed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isFemale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isInNativeTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isInPremiumTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isInSkin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isInTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isLockedByVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isMaxCurrentVehicleSkillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isMaxRoleEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isMaxRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isMaxSkillEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isRestorable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isSearchableByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isSearchableBySkinName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 787, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isUntrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.itemTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.lastUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.loreDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.maxSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.nationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.nativeTankRealRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.newBonusSkillsCountByRole

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.newFreeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.newSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.rankUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.realRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.rebuildSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 918, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.roleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.roleUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.roles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 881, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.rolesInNativeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 893, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.selectedFreeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.setBrotherhoodActivity

- Kind: method
- Signature: (self, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "active"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 909, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.setCombinedRoles

- Kind: method
- Signature: (self, combinedRoles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "combinedRoles"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 915, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.skillAlreadyLearned

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 809, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.skillIsInProgress

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 812, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.skillRoles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.skills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.skillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.skillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.skillsEfficiencyXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.skillsInProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.skillsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.skillsMap

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.skin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.skinID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.updateBonusesFromVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.vehicleBonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.vehicleDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.vehicleInvID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.vehicleNativeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.vehicleNativeType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.vehicleSlotIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.Tuple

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

### gui.impl.lobby.crew.crew_helpers.skill_helpers.formatDescription

- Kind: function
- Signature: (description, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "description", 
      "params"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/skill_helpers.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.generateCompactDescr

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

### gui.impl.lobby.crew.crew_helpers.skill_helpers.getMaxSkillsEffAndLikeOwnVehTman

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "tankman", 
      "tankmanVehicle", 
      "itemsFactory", 
      "removeSkillCopies"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/skill_helpers.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.getRoleBySkillName

- Kind: function
- Signature: (skillName, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "skillName"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/skill_helpers.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.getSkillDescrArgs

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
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/skill_presenter_helper.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.getSkillDescription

- Kind: function
- Signature: (tankman, skill, skillLevel, skillBooster, isCmpSkill, isFakeSkillLvl, isIrrelevant)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "tankman", 
      "skill", 
      "skillLevel", 
      "skillBooster", 
      "isCmpSkill", 
      "isFakeSkillLvl", 
      "isIrrelevant"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/skill_helpers.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.getSkillParams

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "tankman", 
      "tankmanVehicle", 
      "skillBooster", 
      "skill", 
      "skillName", 
      "skillLevel", 
      "isFakeSkill", 
      "isIrrelevant", 
      "isBonusSkill"
    ], 
    "code_flags": 3, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/skill_helpers.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.getSkillsLevelsForXp

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "tankman", 
      "possibleXp"
    ], 
    "code_flags": 67, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/skill_helpers.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.getTmanNewSkillCount

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "tankman", 
      "useOnlyFull", 
      "withFree"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/skill_helpers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.getTmanWithSkill

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "tankman", 
      "tankmanVehicle", 
      "skill", 
      "itemsFactory", 
      "isBonus"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/skill_helpers.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.getVehicleWithSkilledTman

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "skilledTman", 
      "tankman", 
      "tankmanVehicle", 
      "skillName"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/skill_helpers.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.isTankmanSkillIrrelevant

- Kind: function
- Signature: (tankman, skill)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "tankman", 
      "skill"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/skill_helpers.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.packBase

- Kind: function
- Signature: (descrArgs, skillLevel, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "descrArgs", 
      "skillLevel"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/skill_parameters/skills_packers.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.quickEarnCrewSkills

- Kind: function
- Signature: (crew, selectedTankmanID, personalXP, commonXP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "crew", 
      "selectedTankmanID", 
      "personalXP", 
      "commonXP"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/skill_helpers.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.quickEarnTmanSkills

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "tankman", 
      "possibleXp", 
      "ignoreEfficiency"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/skill_helpers.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_helpers.sortCrew

- Kind: function
- Signature: (crewItems, crewRoles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "crewItems", 
      "crewRoles"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 3113, 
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

- gui.impl.lobby.crew.crew_helpers.skill_helpers.CrewConstants — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_helpers.CrewConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.CrewConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter._cmp (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter.formatLvl (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter.makeRealLvl (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter.roundLvl (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter.formattedSkillLvl (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter.intSkillLvl (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter.isSkillLvl (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter.lvlCostXp (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter.realSkillLvl (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter.residualXp (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.SkillLvlFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman._Tankman__packSkill (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman._buildSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman._buildSkillsMap (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman._compare (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman._equippedSkinID (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.allSkillsLearned (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.availableSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.bonusRoles (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.brotherhoodIsActive (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.buildBonusSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.canHaveBoosterBonus (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.canLearnSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.getDescription (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.getExtensionLessIconWithSkin (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.getFullUserNameWithSkin (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.getKpi (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.getNextLevelXpCost (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.getNextSkillXpCost (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.getPossibleSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.getPossibleSkillsByRole (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.getVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.hasNewSkill (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.hasSkillToLearn (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isLockedByVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isRestorable (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isSearchableByName (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isSearchableBySkinName (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.rebuildSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.roles (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.rolesInNativeVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.setBrotherhoodActivity (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.setCombinedRoles (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.skillAlreadyLearned (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.skillIsInProgress (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.updateBonusesFromVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.bigIconDynAccessorWithSkin (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.bonusSkills (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.bonusSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.bonusSkillsCountByRole (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.bonusSkillsLevels (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.bonusSlotsLevels (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.canUseSkillsInCurrentVehicle (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.combinedRoles (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.crewLevelIncrease (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.currentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.descriptor (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.dismissedAt (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.earnedSkills (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.earnedSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.efficiencyRoleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.extensionLessIcon (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.extensionLessIconRank (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.firstUserName (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.freeSkills (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.freeSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.freeSkillsNames (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.fullUserName (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.hasLowEfficiencyOnCurrentVehicle (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.icon (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.iconRank (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.invID (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isDismissed (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isFemale (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isInNativeTank (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isInPremiumTank (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isInSkin (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isInTank (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isMaxCurrentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isMaxRoleEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isMaxRoleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isMaxSkillEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.isUntrained (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.itemTypeID (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.itemTypeName (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.lastUserName (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.loreDescription (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.maxSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.nationID (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.nativeTankRealRoleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.newBonusSkillsCountByRole (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.newFreeSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.newSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.rankUserName (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.realRoleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.role (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.roleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.roleUserName (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.selectedFreeSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.skillRoles (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.skills (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.skillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.skillsEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.skillsEfficiencyXP (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.skillsInProgress (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.skillsLevels (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.skillsMap (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.skin (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.skinID (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.vehicleBonuses (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.vehicleDescr (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.vehicleInvID (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.vehicleNativeDescr (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.vehicleNativeType (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman.vehicleSlotIdx (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tankman — INHERITS → gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.skill_helpers.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.skill_helpers — IMPORTS → copy (Runtime module namespace reference)
- gui.impl.lobby.crew.crew_helpers.skill_helpers — IMPORTS → items.components.perks_constants (Runtime module namespace reference)
- gui.impl.lobby.crew.crew_helpers.skill_helpers — IMPORTS → items.tankmen (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:19:50Z | runtime_introspection | Read-only REPL inventory: 141 symbols and 122 relationships.
