# web.web_client_api.shop.crew runtime API

- Module: web.web_client_api.shop.crew
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:38Z
- Symbols: 249
- Resources: 0

## Runtime symbols

### web.web_client_api.shop.crew

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "GUI_NATIONS", 
    "PredicateCondition", 
    "R", 
    "RequestCriteria", 
    "ShopCrewCriteria", 
    "TManGender", 
    "TManLocation", 
    "Tankman", 
    "TankmanDescr", 
    "VEHICLE_CLASS_NAME", 
    "VEHICLE_TYPES_ORDER_INDICES", 
    "_EMPTY_STR", 
    "_INVALID_VALUE", 
    "_NEWBIE", 
    "_NEW_SKILL", 
    "_ShopRecruit", 
    "_ShopTankman", 
    "_UNDEFINED", 
    "_iterNationGroups", 
    "_iterNationsConfigs", 
    "_makePassport", 
    "_recruit", 
    "absolute_import", 
    "backport", 
    "first", 
    "generateCompactDescr", 
    "getNationConfig", 
    "makeTankman", 
    "nations", 
    "typing", 
    "viewvalues"
  ]
}

### web.web_client_api.shop.crew.PredicateCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getIntCDProtector", 
    "lookInInventory"
  ], 
  "bases": [
    "gui.shared.utils.requesters.ItemsRequester._CriteriaCondition"
  ]
}

### web.web_client_api.shop.crew.PredicateCondition.getIntCDProtector

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.PredicateCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.crew.PredicateCondition.lookInInventory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.PredicateCondition", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.crew.RequestCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "conditions", 
    "getConditions", 
    "getIntCDProtector", 
    "lookInInventory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.shop.crew.RequestCriteria.conditions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.RequestCriteria"
}

### web.web_client_api.shop.crew.RequestCriteria.getConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.RequestCriteria", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.crew.RequestCriteria.getIntCDProtector

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.RequestCriteria", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.crew.RequestCriteria.lookInInventory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.RequestCriteria", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.crew.ShopCrewCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "PREMIUM"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.shop.crew.TManGender

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "FEMALE", 
    "MALE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "web.web_client_api.common._Enum"
  ]
}

### web.web_client_api.shop.crew.TManLocation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BARRACKS", 
    "DEMOBILIZED", 
    "NEWBIES", 
    "TANKS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "web.web_client_api.common._Enum"
  ]
}

### web.web_client_api.shop.crew.Tankman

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

### web.web_client_api.shop.crew.Tankman._Tankman__packSkill

- Kind: method
- Signature: (self, skillItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.Tankman", 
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

### web.web_client_api.shop.crew.Tankman._buildSkills

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.Tankman", 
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

### web.web_client_api.shop.crew.Tankman._buildSkillsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.Tankman", 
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

### web.web_client_api.shop.crew.Tankman._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.Tankman", 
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

### web.web_client_api.shop.crew.Tankman._equippedSkinID

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.Tankman", 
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

### web.web_client_api.shop.crew.Tankman.allSkillsLearned

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.Tankman", 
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

### web.web_client_api.shop.crew.Tankman.availableSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.Tankman", 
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

### web.web_client_api.shop.crew.Tankman.bigIconDynAccessorWithSkin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.bonusRoles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.Tankman", 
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

### web.web_client_api.shop.crew.Tankman.bonusSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.bonusSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.bonusSkillsCountByRole

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.bonusSkillsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.bonusSlotsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.brotherhoodIsActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.Tankman", 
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

### web.web_client_api.shop.crew.Tankman.buildBonusSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.Tankman", 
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

### web.web_client_api.shop.crew.Tankman.canHaveBoosterBonus

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.Tankman", 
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

### web.web_client_api.shop.crew.Tankman.canLearnSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.Tankman", 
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

### web.web_client_api.shop.crew.Tankman.canUseSkillsInCurrentVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.combinedRoles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.crewLevelIncrease

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.currentVehicleSkillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.descriptor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.dismissedAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.earnedSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.earnedSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.efficiencyRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.extensionLessIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.extensionLessIconRank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.firstUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.freeSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.freeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.freeSkillsNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.fullUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.Tankman", 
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

### web.web_client_api.shop.crew.Tankman.getExtensionLessIconWithSkin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.Tankman", 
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

### web.web_client_api.shop.crew.Tankman.getFullUserNameWithSkin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.Tankman", 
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

### web.web_client_api.shop.crew.Tankman.getKpi

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.Tankman", 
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

### web.web_client_api.shop.crew.Tankman.getNextLevelXpCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.Tankman", 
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

### web.web_client_api.shop.crew.Tankman.getNextSkillXpCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.Tankman", 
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

### web.web_client_api.shop.crew.Tankman.getPossibleSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.Tankman", 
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

### web.web_client_api.shop.crew.Tankman.getPossibleSkillsByRole

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.Tankman", 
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

### web.web_client_api.shop.crew.Tankman.getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.Tankman", 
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

### web.web_client_api.shop.crew.Tankman.hasLowEfficiencyOnCurrentVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.hasNewSkill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.Tankman", 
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

### web.web_client_api.shop.crew.Tankman.hasSkillToLearn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.Tankman", 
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

### web.web_client_api.shop.crew.Tankman.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.iconRank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.isDismissed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.isFemale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.isInNativeTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.isInPremiumTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.isInSkin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.isInTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.isLockedByVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.Tankman", 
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

### web.web_client_api.shop.crew.Tankman.isMaxCurrentVehicleSkillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.isMaxRoleEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.isMaxRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.isMaxSkillEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.isRestorable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.Tankman", 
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

### web.web_client_api.shop.crew.Tankman.isSearchableByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.Tankman", 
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

### web.web_client_api.shop.crew.Tankman.isSearchableBySkinName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.Tankman", 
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

### web.web_client_api.shop.crew.Tankman.isUntrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.itemTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.lastUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.loreDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.maxSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.nationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.nativeTankRealRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.newBonusSkillsCountByRole

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.newFreeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.newSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.rankUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.realRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.rebuildSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.Tankman", 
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

### web.web_client_api.shop.crew.Tankman.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.roleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.roleUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.roles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.Tankman", 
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

### web.web_client_api.shop.crew.Tankman.rolesInNativeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.Tankman", 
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

### web.web_client_api.shop.crew.Tankman.selectedFreeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.setBrotherhoodActivity

- Kind: method
- Signature: (self, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.Tankman", 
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

### web.web_client_api.shop.crew.Tankman.setCombinedRoles

- Kind: method
- Signature: (self, combinedRoles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.Tankman", 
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

### web.web_client_api.shop.crew.Tankman.skillAlreadyLearned

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.Tankman", 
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

### web.web_client_api.shop.crew.Tankman.skillIsInProgress

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.Tankman", 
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

### web.web_client_api.shop.crew.Tankman.skillRoles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.skills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.skillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.skillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.skillsEfficiencyXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.skillsInProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.skillsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.skillsMap

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.skin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.skinID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.updateBonusesFromVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.Tankman", 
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

### web.web_client_api.shop.crew.Tankman.vehicleBonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.vehicleDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.vehicleInvID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.vehicleNativeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.vehicleNativeType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.Tankman.vehicleSlotIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.Tankman"
}

### web.web_client_api.shop.crew.TankmanDescr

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

### web.web_client_api.shop.crew.TankmanDescr._TankmanDescr__findAffordableLevel

- Kind: method
- Signature: (self, currentLevel, skillNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr._TankmanDescr__initBonusSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr._TankmanDescr__initFromCompactDescr

- Kind: method
- Signature: (self, compactDescr, battleOnly)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr._TankmanDescr__levelUpLastSkill

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr._TankmanDescr__paramsOnVehicle

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr._TankmanDescr__readSkills

- Kind: method
- Signature: (self, cd, numSkills)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr._updateRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.addSkill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.addXP

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.bonusSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

### web.web_client_api.shop.crew.TankmanDescr.bonusSkillsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

### web.web_client_api.shop.crew.TankmanDescr.checkCrewRestrictionsByVehicleTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.checkRestrictionsByVehicleTags

- Kind: method
- Signature: (self, restrictionType, errorMessage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.checkSkillsRestrictionsByVehicleTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.dropIrrelevantSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.dropSkill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.dropSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.earnedSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

### web.web_client_api.shop.crew.TankmanDescr.earnedSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

### web.web_client_api.shop.crew.TankmanDescr.freeSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

### web.web_client_api.shop.crew.TankmanDescr.freeXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

### web.web_client_api.shop.crew.TankmanDescr.getActiveBonusSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.getActiveSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.getActiveSkillsMask

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.getBattleXpGainFactor

- Kind: method
- Signature: (self, vehicleType, commanderTutorXpBonusFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.getBonusSkillsForRole

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.getFullSkillsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.getNewBonusSkillsCount

- Kind: method
- Signature: (self, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.getNewSkillsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.getPassport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.getPossibleBonusSkills

- Kind: method
- Signature: (self, bonusRoles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.getResidualXpForNextSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.getRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.getRoleBonusSkills

- Kind: method
- Signature: (self, activeRoles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.getSkillLevelFromXp

- Kind: method
- Signature: (skillsNum, availableXp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.getSkillsCountFromXp

- Kind: method
- Signature: (availableXp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.getSkillsMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.getTotalSkillsProgress

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.getTotalSkillsProgressPercent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.getXpCostForSkillsLevels

- Kind: method
- Signature: (lastSkillLevel, lastSkillSeqNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.gid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

### web.web_client_api.shop.crew.TankmanDescr.group

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

### web.web_client_api.shop.crew.TankmanDescr.hasMaxEfficiency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.hasSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.irrelevantSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

### web.web_client_api.shop.crew.TankmanDescr.isFreeDropSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.isFreeSkillCompletionRequiped

- Kind: method
- Signature: (self, curUtilization)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.isMaxSkillXp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.isMaxedXp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.isOwnVehicleOrPremium

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.isRestorable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

### web.web_client_api.shop.crew.TankmanDescr.kpi

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

### web.web_client_api.shop.crew.TankmanDescr.lastSkillLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

### web.web_client_api.shop.crew.TankmanDescr.lastSkillNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

### web.web_client_api.shop.crew.TankmanDescr.lastSkillSeqNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

### web.web_client_api.shop.crew.TankmanDescr.levelUpXpCost

- Kind: method
- Signature: (fromSkillLevel, skillSeqNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.makeCompactDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.maxSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

### web.web_client_api.shop.crew.TankmanDescr.nativeRoles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

### web.web_client_api.shop.crew.TankmanDescr.needEfficiencyXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

### web.web_client_api.shop.crew.TankmanDescr.needXpForMaxSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

### web.web_client_api.shop.crew.TankmanDescr.needXpForVeteran

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

### web.web_client_api.shop.crew.TankmanDescr.newFreeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

### web.web_client_api.shop.crew.TankmanDescr.replaceFreeSkill

- Kind: method
- Signature: (self, oldSkillName, newSkillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.replacePassport

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.respecialize

- Kind: method
- Signature: (self, newVehicleTypeID, newSkillsEfficiency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.roleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

### web.web_client_api.shop.crew.TankmanDescr.roleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

### web.web_client_api.shop.crew.TankmanDescr.selectedBonusSkillsCount

- Kind: method
- Signature: (self, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.selectedFreeSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

### web.web_client_api.shop.crew.TankmanDescr.selectedFreeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

### web.web_client_api.shop.crew.TankmanDescr.selectedSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

### web.web_client_api.shop.crew.TankmanDescr.selectedSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

### web.web_client_api.shop.crew.TankmanDescr.skillLevel

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.skillLevels

- Kind: method
- Signature: (self, activeRoles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.skillUpXpCost

- Kind: method
- Signature: (lastSkillSeqNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.skills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

### web.web_client_api.shop.crew.TankmanDescr.skillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

### web.web_client_api.shop.crew.TankmanDescr.totalBonusSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

### web.web_client_api.shop.crew.TankmanDescr.totalMajorSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

### web.web_client_api.shop.crew.TankmanDescr.totalXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.truncateXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.validatePassport

- Kind: method
- Signature: (self, isPremium, isFemale, fnGroupID, firstNameID, lnGroupID, lastNameID, iGroupID, iconID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.validateSkill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.validateSkillEquipment

- Kind: method
- Signature: (self, vehDescr, idxInCrew, equipment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.validateSkillUtilization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr", 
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

### web.web_client_api.shop.crew.TankmanDescr.vehicleTypeCompDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew.TankmanDescr"
}

### web.web_client_api.shop.crew.VEHICLE_CLASS_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AT_SPG", 
    "HEAVY_TANK", 
    "LIGHT_TANK", 
    "MEDIUM_TANK", 
    "SPG"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### web.web_client_api.shop.crew._EMPTY_STR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### web.web_client_api.shop.crew._INVALID_VALUE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### web.web_client_api.shop.crew._NEWBIE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### web.web_client_api.shop.crew._NEW_SKILL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### web.web_client_api.shop.crew._ShopRecruit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_ShopRecruit__R_CREW", 
    "_ShopRecruit__getNewbieStr", 
    "groupName", 
    "iconRank", 
    "iconRole", 
    "location", 
    "nationID", 
    "nationName", 
    "nationUserName", 
    "rankID", 
    "rankUserName", 
    "role", 
    "roleID", 
    "roleName", 
    "roleUserName", 
    "vehicleNativeDescr"
  ], 
  "bases": [
    "web.web_client_api.shop.crew._ShopTankman"
  ]
}

### web.web_client_api.shop.crew._ShopRecruit._ShopRecruit__getNewbieStr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew._ShopRecruit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/crew.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.crew._ShopRecruit.groupName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew._ShopRecruit"
}

### web.web_client_api.shop.crew._ShopRecruit.iconRank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew._ShopRecruit"
}

### web.web_client_api.shop.crew._ShopRecruit.iconRole

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew._ShopRecruit"
}

### web.web_client_api.shop.crew._ShopRecruit.location

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew._ShopRecruit"
}

### web.web_client_api.shop.crew._ShopRecruit.nationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew._ShopRecruit"
}

### web.web_client_api.shop.crew._ShopRecruit.nationName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew._ShopRecruit"
}

### web.web_client_api.shop.crew._ShopRecruit.nationUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew._ShopRecruit"
}

### web.web_client_api.shop.crew._ShopRecruit.rankID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew._ShopRecruit"
}

### web.web_client_api.shop.crew._ShopRecruit.rankUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew._ShopRecruit"
}

### web.web_client_api.shop.crew._ShopRecruit.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew._ShopRecruit"
}

### web.web_client_api.shop.crew._ShopRecruit.roleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew._ShopRecruit"
}

### web.web_client_api.shop.crew._ShopRecruit.roleName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew._ShopRecruit"
}

### web.web_client_api.shop.crew._ShopRecruit.roleUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew._ShopRecruit"
}

### web.web_client_api.shop.crew._ShopRecruit.vehicleNativeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew._ShopRecruit"
}

### web.web_client_api.shop.crew._ShopTankman

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_getNationGroup", 
    "gender", 
    "groupName", 
    "isPremium", 
    "location", 
    "nationName", 
    "nationUserName", 
    "rankID", 
    "role", 
    "roleID", 
    "roleName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.shop.crew._ShopTankman._getNationGroup

- Kind: method
- Signature: (nationID, isPremium, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.crew._ShopTankman", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "nationID", 
      "isPremium", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/crew.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.crew._ShopTankman.gender

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew._ShopTankman"
}

### web.web_client_api.shop.crew._ShopTankman.groupName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew._ShopTankman"
}

### web.web_client_api.shop.crew._ShopTankman.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew._ShopTankman"
}

### web.web_client_api.shop.crew._ShopTankman.location

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew._ShopTankman"
}

### web.web_client_api.shop.crew._ShopTankman.nationName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew._ShopTankman"
}

### web.web_client_api.shop.crew._ShopTankman.nationUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew._ShopTankman"
}

### web.web_client_api.shop.crew._ShopTankman.rankID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew._ShopTankman"
}

### web.web_client_api.shop.crew._ShopTankman.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew._ShopTankman"
}

### web.web_client_api.shop.crew._ShopTankman.roleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew._ShopTankman"
}

### web.web_client_api.shop.crew._ShopTankman.roleName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.crew._ShopTankman"
}

### web.web_client_api.shop.crew._UNDEFINED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### web.web_client_api.shop.crew._iterNationGroups

- Kind: function
- Signature: (config, isPremium, groupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "config", 
      "isPremium", 
      "groupName"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/crew.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.crew._iterNationsConfigs

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/crew.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.crew._makePassport

- Kind: function
- Signature: (recruitInfo, nationGroup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "recruitInfo", 
      "nationGroup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/crew.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.crew._recruit

- Kind: function
- Signature: (recruitInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "recruitInfo"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/crew.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.crew.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.crew.generateCompactDescr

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

### web.web_client_api.shop.crew.getNationConfig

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

### web.web_client_api.shop.crew.makeTankman

- Kind: function
- Signature: (crewItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "crewItem"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/shop/crew.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.shop.crew.viewvalues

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- web.web_client_api.shop.crew.PredicateCondition — DECLARES_METHOD → web.web_client_api.shop.crew.PredicateCondition.getIntCDProtector (Runtime class dictionary)
- web.web_client_api.shop.crew.PredicateCondition — DECLARES_METHOD → web.web_client_api.shop.crew.PredicateCondition.lookInInventory (Runtime class dictionary)
- web.web_client_api.shop.crew.PredicateCondition — INHERITS → gui.shared.utils.requesters.ItemsRequester._CriteriaCondition (Runtime class __bases__)
- web.web_client_api.shop.crew.RequestCriteria — DECLARES_METHOD → web.web_client_api.shop.crew.RequestCriteria.getConditions (Runtime class dictionary)
- web.web_client_api.shop.crew.RequestCriteria — DECLARES_METHOD → web.web_client_api.shop.crew.RequestCriteria.getIntCDProtector (Runtime class dictionary)
- web.web_client_api.shop.crew.RequestCriteria — DECLARES_METHOD → web.web_client_api.shop.crew.RequestCriteria.lookInInventory (Runtime class dictionary)
- web.web_client_api.shop.crew.RequestCriteria — DECLARES_PROPERTY → web.web_client_api.shop.crew.RequestCriteria.conditions (Runtime property descriptor)
- web.web_client_api.shop.crew.RequestCriteria — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.crew.ShopCrewCriteria — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.crew.TManGender — INHERITS → web.web_client_api.common._Enum (Runtime class __bases__)
- web.web_client_api.shop.crew.TManLocation — INHERITS → web.web_client_api.common._Enum (Runtime class __bases__)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr._TankmanDescr__findAffordableLevel (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr._TankmanDescr__initBonusSkillLevels (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr._TankmanDescr__initFromCompactDescr (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr._TankmanDescr__levelUpLastSkill (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr._TankmanDescr__paramsOnVehicle (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr._TankmanDescr__readSkills (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr._updateRank (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.addSkill (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.addXP (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.checkCrewRestrictionsByVehicleTags (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.checkRestrictionsByVehicleTags (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.checkSkillsRestrictionsByVehicleTags (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.dropIrrelevantSkills (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.dropSkill (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.dropSkills (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.getActiveBonusSkills (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.getActiveSkills (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.getActiveSkillsMask (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.getBattleXpGainFactor (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.getBonusSkillsForRole (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.getFullSkillsCount (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.getNewBonusSkillsCount (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.getNewSkillsCount (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.getPassport (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.getPossibleBonusSkills (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.getResidualXpForNextSkillLevel (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.getRestrictions (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.getRoleBonusSkills (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.getSkillLevelFromXp (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.getSkillsCountFromXp (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.getSkillsMask (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.getTotalSkillsProgress (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.getTotalSkillsProgressPercent (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.getXpCostForSkillsLevels (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.hasMaxEfficiency (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.hasSkills (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.isFreeDropSkills (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.isFreeSkillCompletionRequiped (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.isMaxSkillXp (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.isMaxedXp (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.isOwnVehicleOrPremium (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.isRestorable (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.levelUpXpCost (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.makeCompactDescr (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.replaceFreeSkill (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.replacePassport (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.respecialize (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.selectedBonusSkillsCount (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.skillLevel (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.skillLevels (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.skillUpXpCost (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.totalXP (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.truncateXP (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.validatePassport (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.validateSkill (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.validateSkillEquipment (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_METHOD → web.web_client_api.shop.crew.TankmanDescr.validateSkillUtilization (Runtime class dictionary)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_PROPERTY → web.web_client_api.shop.crew.TankmanDescr.bonusSkills (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_PROPERTY → web.web_client_api.shop.crew.TankmanDescr.bonusSkillsLevels (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_PROPERTY → web.web_client_api.shop.crew.TankmanDescr.earnedSkills (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_PROPERTY → web.web_client_api.shop.crew.TankmanDescr.earnedSkillsCount (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_PROPERTY → web.web_client_api.shop.crew.TankmanDescr.freeSkills (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_PROPERTY → web.web_client_api.shop.crew.TankmanDescr.freeXP (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_PROPERTY → web.web_client_api.shop.crew.TankmanDescr.gid (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_PROPERTY → web.web_client_api.shop.crew.TankmanDescr.group (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_PROPERTY → web.web_client_api.shop.crew.TankmanDescr.irrelevantSkills (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_PROPERTY → web.web_client_api.shop.crew.TankmanDescr.isUnique (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_PROPERTY → web.web_client_api.shop.crew.TankmanDescr.kpi (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_PROPERTY → web.web_client_api.shop.crew.TankmanDescr.lastSkillLevel (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_PROPERTY → web.web_client_api.shop.crew.TankmanDescr.lastSkillNumber (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_PROPERTY → web.web_client_api.shop.crew.TankmanDescr.lastSkillSeqNumber (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_PROPERTY → web.web_client_api.shop.crew.TankmanDescr.maxSkillsCount (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_PROPERTY → web.web_client_api.shop.crew.TankmanDescr.nativeRoles (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_PROPERTY → web.web_client_api.shop.crew.TankmanDescr.needEfficiencyXP (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_PROPERTY → web.web_client_api.shop.crew.TankmanDescr.needXpForMaxSkills (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_PROPERTY → web.web_client_api.shop.crew.TankmanDescr.needXpForVeteran (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_PROPERTY → web.web_client_api.shop.crew.TankmanDescr.newFreeSkillsCount (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_PROPERTY → web.web_client_api.shop.crew.TankmanDescr.roleID (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_PROPERTY → web.web_client_api.shop.crew.TankmanDescr.roleLevel (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_PROPERTY → web.web_client_api.shop.crew.TankmanDescr.selectedFreeSkills (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_PROPERTY → web.web_client_api.shop.crew.TankmanDescr.selectedFreeSkillsCount (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_PROPERTY → web.web_client_api.shop.crew.TankmanDescr.selectedSkills (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_PROPERTY → web.web_client_api.shop.crew.TankmanDescr.selectedSkillsCount (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_PROPERTY → web.web_client_api.shop.crew.TankmanDescr.skills (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_PROPERTY → web.web_client_api.shop.crew.TankmanDescr.skillsEfficiency (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_PROPERTY → web.web_client_api.shop.crew.TankmanDescr.totalBonusSkills (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_PROPERTY → web.web_client_api.shop.crew.TankmanDescr.totalMajorSkills (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr — DECLARES_PROPERTY → web.web_client_api.shop.crew.TankmanDescr.vehicleTypeCompDescr (Runtime property descriptor)
- web.web_client_api.shop.crew.TankmanDescr — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.crew.Tankman — DECLARES_METHOD → web.web_client_api.shop.crew.Tankman._Tankman__packSkill (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman — DECLARES_METHOD → web.web_client_api.shop.crew.Tankman._buildSkills (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman — DECLARES_METHOD → web.web_client_api.shop.crew.Tankman._buildSkillsMap (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman — DECLARES_METHOD → web.web_client_api.shop.crew.Tankman._compare (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman — DECLARES_METHOD → web.web_client_api.shop.crew.Tankman._equippedSkinID (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman — DECLARES_METHOD → web.web_client_api.shop.crew.Tankman.allSkillsLearned (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman — DECLARES_METHOD → web.web_client_api.shop.crew.Tankman.availableSkills (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman — DECLARES_METHOD → web.web_client_api.shop.crew.Tankman.bonusRoles (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman — DECLARES_METHOD → web.web_client_api.shop.crew.Tankman.brotherhoodIsActive (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman — DECLARES_METHOD → web.web_client_api.shop.crew.Tankman.buildBonusSkills (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman — DECLARES_METHOD → web.web_client_api.shop.crew.Tankman.canHaveBoosterBonus (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman — DECLARES_METHOD → web.web_client_api.shop.crew.Tankman.canLearnSkills (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman — DECLARES_METHOD → web.web_client_api.shop.crew.Tankman.getDescription (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman — DECLARES_METHOD → web.web_client_api.shop.crew.Tankman.getExtensionLessIconWithSkin (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman — DECLARES_METHOD → web.web_client_api.shop.crew.Tankman.getFullUserNameWithSkin (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman — DECLARES_METHOD → web.web_client_api.shop.crew.Tankman.getKpi (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman — DECLARES_METHOD → web.web_client_api.shop.crew.Tankman.getNextLevelXpCost (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman — DECLARES_METHOD → web.web_client_api.shop.crew.Tankman.getNextSkillXpCost (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman — DECLARES_METHOD → web.web_client_api.shop.crew.Tankman.getPossibleSkills (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman — DECLARES_METHOD → web.web_client_api.shop.crew.Tankman.getPossibleSkillsByRole (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman — DECLARES_METHOD → web.web_client_api.shop.crew.Tankman.getVehicle (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman — DECLARES_METHOD → web.web_client_api.shop.crew.Tankman.hasNewSkill (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman — DECLARES_METHOD → web.web_client_api.shop.crew.Tankman.hasSkillToLearn (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman — DECLARES_METHOD → web.web_client_api.shop.crew.Tankman.isLockedByVehicle (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman — DECLARES_METHOD → web.web_client_api.shop.crew.Tankman.isRestorable (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman — DECLARES_METHOD → web.web_client_api.shop.crew.Tankman.isSearchableByName (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman — DECLARES_METHOD → web.web_client_api.shop.crew.Tankman.isSearchableBySkinName (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman — DECLARES_METHOD → web.web_client_api.shop.crew.Tankman.rebuildSkills (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman — DECLARES_METHOD → web.web_client_api.shop.crew.Tankman.roles (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman — DECLARES_METHOD → web.web_client_api.shop.crew.Tankman.rolesInNativeVehicle (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman — DECLARES_METHOD → web.web_client_api.shop.crew.Tankman.setBrotherhoodActivity (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman — DECLARES_METHOD → web.web_client_api.shop.crew.Tankman.setCombinedRoles (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman — DECLARES_METHOD → web.web_client_api.shop.crew.Tankman.skillAlreadyLearned (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman — DECLARES_METHOD → web.web_client_api.shop.crew.Tankman.skillIsInProgress (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman — DECLARES_METHOD → web.web_client_api.shop.crew.Tankman.updateBonusesFromVehicle (Runtime class dictionary)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.bigIconDynAccessorWithSkin (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.bonusSkills (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.bonusSkillsCount (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.bonusSkillsCountByRole (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.bonusSkillsLevels (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.bonusSlotsLevels (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.canUseSkillsInCurrentVehicle (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.combinedRoles (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.crewLevelIncrease (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.currentVehicleSkillsEfficiency (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.descriptor (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.dismissedAt (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.earnedSkills (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.earnedSkillsCount (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.efficiencyRoleLevel (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.extensionLessIcon (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.extensionLessIconRank (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.firstUserName (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.freeSkills (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.freeSkillsCount (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.freeSkillsNames (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.fullUserName (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.hasLowEfficiencyOnCurrentVehicle (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.icon (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.iconRank (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.invID (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.isDismissed (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.isFemale (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.isInNativeTank (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.isInPremiumTank (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.isInSkin (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.isInTank (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.isMaxCurrentVehicleSkillsEfficiency (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.isMaxRoleEfficiency (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.isMaxRoleLevel (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.isMaxSkillEfficiency (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.isUntrained (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.itemTypeID (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.itemTypeName (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.lastUserName (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.loreDescription (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.maxSkillsCount (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.nationID (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.nativeTankRealRoleLevel (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.newBonusSkillsCountByRole (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.newFreeSkillsCount (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.newSkillsCount (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.rankUserName (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.realRoleLevel (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.role (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.roleLevel (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.roleUserName (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.selectedFreeSkillsCount (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.skillRoles (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.skills (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.skillsCount (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.skillsEfficiency (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.skillsEfficiencyXP (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.skillsInProgress (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.skillsLevels (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.skillsMap (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.skin (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.skinID (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.vehicleBonuses (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.vehicleDescr (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.vehicleInvID (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.vehicleNativeDescr (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.vehicleNativeType (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — DECLARES_PROPERTY → web.web_client_api.shop.crew.Tankman.vehicleSlotIdx (Runtime property descriptor)
- web.web_client_api.shop.crew.Tankman — INHERITS → gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- web.web_client_api.shop.crew.VEHICLE_CLASS_NAME — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.web_client_api.shop.crew._ShopRecruit — DECLARES_METHOD → web.web_client_api.shop.crew._ShopRecruit._ShopRecruit__getNewbieStr (Runtime class dictionary)
- web.web_client_api.shop.crew._ShopRecruit — DECLARES_PROPERTY → web.web_client_api.shop.crew._ShopRecruit.groupName (Runtime property descriptor)
- web.web_client_api.shop.crew._ShopRecruit — DECLARES_PROPERTY → web.web_client_api.shop.crew._ShopRecruit.iconRank (Runtime property descriptor)
- web.web_client_api.shop.crew._ShopRecruit — DECLARES_PROPERTY → web.web_client_api.shop.crew._ShopRecruit.iconRole (Runtime property descriptor)
- web.web_client_api.shop.crew._ShopRecruit — DECLARES_PROPERTY → web.web_client_api.shop.crew._ShopRecruit.location (Runtime property descriptor)
- web.web_client_api.shop.crew._ShopRecruit — DECLARES_PROPERTY → web.web_client_api.shop.crew._ShopRecruit.nationID (Runtime property descriptor)
- web.web_client_api.shop.crew._ShopRecruit — DECLARES_PROPERTY → web.web_client_api.shop.crew._ShopRecruit.nationName (Runtime property descriptor)
- web.web_client_api.shop.crew._ShopRecruit — DECLARES_PROPERTY → web.web_client_api.shop.crew._ShopRecruit.nationUserName (Runtime property descriptor)
- web.web_client_api.shop.crew._ShopRecruit — DECLARES_PROPERTY → web.web_client_api.shop.crew._ShopRecruit.rankID (Runtime property descriptor)
- web.web_client_api.shop.crew._ShopRecruit — DECLARES_PROPERTY → web.web_client_api.shop.crew._ShopRecruit.rankUserName (Runtime property descriptor)
- web.web_client_api.shop.crew._ShopRecruit — DECLARES_PROPERTY → web.web_client_api.shop.crew._ShopRecruit.role (Runtime property descriptor)
- web.web_client_api.shop.crew._ShopRecruit — DECLARES_PROPERTY → web.web_client_api.shop.crew._ShopRecruit.roleID (Runtime property descriptor)
- web.web_client_api.shop.crew._ShopRecruit — DECLARES_PROPERTY → web.web_client_api.shop.crew._ShopRecruit.roleName (Runtime property descriptor)
- web.web_client_api.shop.crew._ShopRecruit — DECLARES_PROPERTY → web.web_client_api.shop.crew._ShopRecruit.roleUserName (Runtime property descriptor)
- web.web_client_api.shop.crew._ShopRecruit — DECLARES_PROPERTY → web.web_client_api.shop.crew._ShopRecruit.vehicleNativeDescr (Runtime property descriptor)
- web.web_client_api.shop.crew._ShopRecruit — INHERITS → web.web_client_api.shop.crew._ShopTankman (Runtime class __bases__)
- web.web_client_api.shop.crew._ShopTankman — DECLARES_METHOD → web.web_client_api.shop.crew._ShopTankman._getNationGroup (Runtime class dictionary)
- web.web_client_api.shop.crew._ShopTankman — DECLARES_PROPERTY → web.web_client_api.shop.crew._ShopTankman.gender (Runtime property descriptor)
- web.web_client_api.shop.crew._ShopTankman — DECLARES_PROPERTY → web.web_client_api.shop.crew._ShopTankman.groupName (Runtime property descriptor)
- web.web_client_api.shop.crew._ShopTankman — DECLARES_PROPERTY → web.web_client_api.shop.crew._ShopTankman.isPremium (Runtime property descriptor)
- web.web_client_api.shop.crew._ShopTankman — DECLARES_PROPERTY → web.web_client_api.shop.crew._ShopTankman.location (Runtime property descriptor)
- web.web_client_api.shop.crew._ShopTankman — DECLARES_PROPERTY → web.web_client_api.shop.crew._ShopTankman.nationName (Runtime property descriptor)
- web.web_client_api.shop.crew._ShopTankman — DECLARES_PROPERTY → web.web_client_api.shop.crew._ShopTankman.nationUserName (Runtime property descriptor)
- web.web_client_api.shop.crew._ShopTankman — DECLARES_PROPERTY → web.web_client_api.shop.crew._ShopTankman.rankID (Runtime property descriptor)
- web.web_client_api.shop.crew._ShopTankman — DECLARES_PROPERTY → web.web_client_api.shop.crew._ShopTankman.role (Runtime property descriptor)
- web.web_client_api.shop.crew._ShopTankman — DECLARES_PROPERTY → web.web_client_api.shop.crew._ShopTankman.roleID (Runtime property descriptor)
- web.web_client_api.shop.crew._ShopTankman — DECLARES_PROPERTY → web.web_client_api.shop.crew._ShopTankman.roleName (Runtime property descriptor)
- web.web_client_api.shop.crew._ShopTankman — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.crew — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- web.web_client_api.shop.crew — IMPORTS → nations (Runtime module namespace reference)
- web.web_client_api.shop.crew — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:38Z | runtime_introspection | Read-only REPL inventory: 249 symbols and 237 relationships.
