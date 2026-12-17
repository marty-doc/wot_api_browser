# gui.impl.lobby.crew.crew_helpers.skill_model_setup runtime API

- Module: gui.impl.lobby.crew.crew_helpers.skill_model_setup
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:51Z
- Symbols: 142
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.crew_helpers.skill_model_setup

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BattleBooster", 
    "CONST_CONTAINER", 
    "IItemsCache", 
    "ModelProps", 
    "SkillModel", 
    "Tankman", 
    "defaultPropsGetters", 
    "dependency", 
    "getBattleBooster", 
    "getIsIrrelevant", 
    "getIsZero", 
    "getModelBattleBooster", 
    "getRoleName", 
    "getSkillIconName", 
    "getSkillLevel", 
    "getSkillName", 
    "isSkillLearnt", 
    "skillModelSetup", 
    "skillSimpleModelSetup", 
    "typing"
  ]
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.BattleBooster

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "IMPROVED", 
    "LEARNED", 
    "NONE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache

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

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache", 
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

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache", 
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

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache", 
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

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache", 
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

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.ModelProps

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BATTLE_BOOSTER", 
    "ICON_NAME", 
    "IS_IRRELEVANT", 
    "IS_ZERO", 
    "LEVEL", 
    "NAME", 
    "ROLE_NAME"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getBattleBooster", 
    "getIsIrrelevant", 
    "getIsZero", 
    "setBattleBooster", 
    "setIsIrrelevant", 
    "setIsZero"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_simple_model.SkillSimpleModel"
  ]
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel.getBattleBooster

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel.getIsIrrelevant

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel.getIsZero

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel.setBattleBooster

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel.setIsIrrelevant

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel.setIsZero

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman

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

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman._Tankman__packSkill

- Kind: method
- Signature: (self, skillItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman", 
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

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman._buildSkills

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman", 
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

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman._buildSkillsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman", 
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

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman", 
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

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman._equippedSkinID

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman", 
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

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.allSkillsLearned

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman", 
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

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.availableSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman", 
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

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.bigIconDynAccessorWithSkin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.bonusRoles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman", 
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

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.bonusSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.bonusSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.bonusSkillsCountByRole

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.bonusSkillsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.bonusSlotsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.brotherhoodIsActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman", 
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

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.buildBonusSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman", 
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

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.canHaveBoosterBonus

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman", 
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

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.canLearnSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman", 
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

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.canUseSkillsInCurrentVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.combinedRoles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.crewLevelIncrease

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.currentVehicleSkillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.descriptor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.dismissedAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.earnedSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.earnedSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.efficiencyRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.extensionLessIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.extensionLessIconRank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.firstUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.freeSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.freeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.freeSkillsNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.fullUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman", 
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

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.getExtensionLessIconWithSkin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman", 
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

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.getFullUserNameWithSkin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman", 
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

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.getKpi

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman", 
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

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.getNextLevelXpCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman", 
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

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.getNextSkillXpCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman", 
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

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.getPossibleSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman", 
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

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.getPossibleSkillsByRole

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman", 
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

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman", 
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

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.hasLowEfficiencyOnCurrentVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.hasNewSkill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman", 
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

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.hasSkillToLearn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman", 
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

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.iconRank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isDismissed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isFemale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isInNativeTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isInPremiumTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isInSkin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isInTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isLockedByVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman", 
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

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isMaxCurrentVehicleSkillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isMaxRoleEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isMaxRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isMaxSkillEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isRestorable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman", 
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

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isSearchableByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman", 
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

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isSearchableBySkinName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman", 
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

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isUntrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.itemTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.lastUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.loreDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.maxSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.nationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.nativeTankRealRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.newBonusSkillsCountByRole

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.newFreeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.newSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.rankUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.realRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.rebuildSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman", 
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

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.roleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.roleUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.roles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman", 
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

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.rolesInNativeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman", 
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

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.selectedFreeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.setBrotherhoodActivity

- Kind: method
- Signature: (self, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman", 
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

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.setCombinedRoles

- Kind: method
- Signature: (self, combinedRoles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman", 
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

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.skillAlreadyLearned

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman", 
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

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.skillIsInProgress

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman", 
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

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.skillRoles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.skills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.skillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.skillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.skillsEfficiencyXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.skillsInProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.skillsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.skillsMap

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.skin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.skinID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.updateBonusesFromVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman", 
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

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.vehicleBonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.vehicleDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.vehicleInvID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.vehicleNativeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.vehicleNativeType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.vehicleSlotIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman"
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.getBattleBooster

- Kind: function
- Signature: (vehicle, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicle", 
      "skillName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 1304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.getIsIrrelevant

- Kind: function
- Signature: (skill, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "skill"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/skill_model_setup.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.getIsZero

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "skill", 
      "tankman", 
      "role", 
      "isZero"
    ], 
    "code_flags": 75, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/skill_model_setup.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.getModelBattleBooster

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

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.getRoleName

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "skill", 
      "roleName"
    ], 
    "code_flags": 75, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/skill_model_setup.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.getSkillIconName

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "skill", 
      "iconName"
    ], 
    "code_flags": 75, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/skill_model_setup.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.getSkillLevel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "skill", 
      "skillLevel"
    ], 
    "code_flags": 75, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/skill_model_setup.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.getSkillName

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "skill", 
      "skillName"
    ], 
    "code_flags": 75, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/skill_model_setup.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.isSkillLearnt

- Kind: function
- Signature: (skillName, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "skillName", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 1197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.skillModelSetup

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "model", 
      "customGetters", 
      "checkIrrelevant"
    ], 
    "code_flags": 75, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/skill_model_setup.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.crew_helpers.skill_model_setup.skillSimpleModelSetup

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "model", 
      "customGetters"
    ], 
    "code_flags": 75, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/skill_model_setup.py", 
    "first_line": 56, 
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

- gui.impl.lobby.crew.crew_helpers.skill_model_setup.BattleBooster — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.ModelProps — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel.getBattleBooster (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel.getIsIrrelevant (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel.getIsZero (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel.setBattleBooster (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel.setIsIrrelevant (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel.setIsZero (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.SkillModel — INHERITS → gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_simple_model.SkillSimpleModel (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman._Tankman__packSkill (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman._buildSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman._buildSkillsMap (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman._compare (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman._equippedSkinID (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.allSkillsLearned (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.availableSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.bonusRoles (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.brotherhoodIsActive (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.buildBonusSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.canHaveBoosterBonus (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.canLearnSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.getDescription (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.getExtensionLessIconWithSkin (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.getFullUserNameWithSkin (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.getKpi (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.getNextLevelXpCost (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.getNextSkillXpCost (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.getPossibleSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.getPossibleSkillsByRole (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.getVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.hasNewSkill (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.hasSkillToLearn (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isLockedByVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isRestorable (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isSearchableByName (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isSearchableBySkinName (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.rebuildSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.roles (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.rolesInNativeVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.setBrotherhoodActivity (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.setCombinedRoles (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.skillAlreadyLearned (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.skillIsInProgress (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.updateBonusesFromVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.bigIconDynAccessorWithSkin (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.bonusSkills (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.bonusSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.bonusSkillsCountByRole (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.bonusSkillsLevels (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.bonusSlotsLevels (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.canUseSkillsInCurrentVehicle (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.combinedRoles (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.crewLevelIncrease (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.currentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.descriptor (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.dismissedAt (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.earnedSkills (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.earnedSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.efficiencyRoleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.extensionLessIcon (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.extensionLessIconRank (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.firstUserName (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.freeSkills (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.freeSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.freeSkillsNames (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.fullUserName (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.hasLowEfficiencyOnCurrentVehicle (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.icon (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.iconRank (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.invID (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isDismissed (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isFemale (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isInNativeTank (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isInPremiumTank (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isInSkin (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isInTank (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isMaxCurrentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isMaxRoleEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isMaxRoleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isMaxSkillEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.isUntrained (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.itemTypeID (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.itemTypeName (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.lastUserName (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.loreDescription (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.maxSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.nationID (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.nativeTankRealRoleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.newBonusSkillsCountByRole (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.newFreeSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.newSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.rankUserName (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.realRoleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.role (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.roleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.roleUserName (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.selectedFreeSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.skillRoles (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.skills (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.skillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.skillsEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.skillsEfficiencyXP (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.skillsInProgress (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.skillsLevels (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.skillsMap (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.skin (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.skinID (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.vehicleBonuses (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.vehicleDescr (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.vehicleInvID (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.vehicleNativeDescr (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.vehicleNativeType (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman.vehicleSlotIdx (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup.Tankman — INHERITS → gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.crew.crew_helpers.skill_model_setup — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:19:51Z | runtime_introspection | Read-only REPL inventory: 142 symbols and 132 relationships.
