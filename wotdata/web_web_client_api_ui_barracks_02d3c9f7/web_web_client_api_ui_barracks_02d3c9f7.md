# web.web_client_api.ui.barracks runtime API

- Module: web.web_client_api.ui.barracks
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:44Z
- Symbols: 145
- Resources: 0

## Runtime symbols

### web.web_client_api.ui.barracks

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "BARRACKS_CONSTANTS", 
    "BarracksWebApiMixin", 
    "Field", 
    "IItemsCache", 
    "ITEM_TYPES", 
    "REQ_CRITERIA", 
    "TManLocation", 
    "Tankman", 
    "VEHICLE_CLASS_TAGS", 
    "W2CSchema", 
    "WebCommandException", 
    "_ALL", 
    "_BarracksTabSchema", 
    "_LOCATION", 
    "_TANKMAN_ROLES", 
    "_VEHICLE_CLASSES", 
    "_isOverParam", 
    "_isValidParam", 
    "_isValidTankType", 
    "_isValidTankmanLocation", 
    "_isValidTankmanRole", 
    "_logger", 
    "_makeCriteria", 
    "absolute_import", 
    "basestring", 
    "dependency", 
    "first", 
    "logging", 
    "parseIntCompactDescr", 
    "shared_events", 
    "w2c"
  ]
}

### web.web_client_api.ui.barracks.BARRACKS_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "LOCATION_FILTERS", 
    "LOCATION_FILTER_BARRACKS", 
    "LOCATION_FILTER_BARRACKS_AND_TANKS", 
    "LOCATION_FILTER_DISMISSED", 
    "LOCATION_FILTER_NOT_RECRUITED", 
    "LOCATION_FILTER_TANKS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.ui.barracks.BarracksWebApiMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_BarracksWebApiMixin__itemsCache", 
    "openBarracks"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.ui.barracks.BarracksWebApiMixin.openBarracks

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.barracks.BarracksWebApiMixin", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.ui.barracks.Field

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.ui.barracks.Field.hasType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.barracks.Field", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ui.barracks.Field.hasValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.barracks.Field", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ui.barracks.IItemsCache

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

### web.web_client_api.ui.barracks.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.IItemsCache"
}

### web.web_client_api.ui.barracks.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.barracks.IItemsCache", 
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

### web.web_client_api.ui.barracks.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.barracks.IItemsCache", 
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

### web.web_client_api.ui.barracks.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.IItemsCache"
}

### web.web_client_api.ui.barracks.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.barracks.IItemsCache", 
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

### web.web_client_api.ui.barracks.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.barracks.IItemsCache", 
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

### web.web_client_api.ui.barracks.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.IItemsCache"
}

### web.web_client_api.ui.barracks.ITEM_TYPES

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

### web.web_client_api.ui.barracks.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.ui.barracks.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.barracks.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ui.barracks.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.barracks.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "innationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ui.barracks.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.barracks.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemsList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ui.barracks.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.barracks.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### web.web_client_api.ui.barracks.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.barracks.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### web.web_client_api.ui.barracks.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.barracks.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "nationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ui.barracks.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.barracks.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemsTypeID", 
      "condition"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ui.barracks.TManLocation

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

### web.web_client_api.ui.barracks.Tankman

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

### web.web_client_api.ui.barracks.Tankman._Tankman__packSkill

- Kind: method
- Signature: (self, skillItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.barracks.Tankman", 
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

### web.web_client_api.ui.barracks.Tankman._buildSkills

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.barracks.Tankman", 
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

### web.web_client_api.ui.barracks.Tankman._buildSkillsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.barracks.Tankman", 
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

### web.web_client_api.ui.barracks.Tankman._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.barracks.Tankman", 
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

### web.web_client_api.ui.barracks.Tankman._equippedSkinID

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.barracks.Tankman", 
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

### web.web_client_api.ui.barracks.Tankman.allSkillsLearned

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.barracks.Tankman", 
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

### web.web_client_api.ui.barracks.Tankman.availableSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.barracks.Tankman", 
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

### web.web_client_api.ui.barracks.Tankman.bigIconDynAccessorWithSkin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.bonusRoles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.barracks.Tankman", 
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

### web.web_client_api.ui.barracks.Tankman.bonusSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.bonusSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.bonusSkillsCountByRole

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.bonusSkillsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.bonusSlotsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.brotherhoodIsActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.barracks.Tankman", 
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

### web.web_client_api.ui.barracks.Tankman.buildBonusSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.barracks.Tankman", 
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

### web.web_client_api.ui.barracks.Tankman.canHaveBoosterBonus

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.barracks.Tankman", 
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

### web.web_client_api.ui.barracks.Tankman.canLearnSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.barracks.Tankman", 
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

### web.web_client_api.ui.barracks.Tankman.canUseSkillsInCurrentVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.combinedRoles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.crewLevelIncrease

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.currentVehicleSkillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.descriptor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.dismissedAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.earnedSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.earnedSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.efficiencyRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.extensionLessIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.extensionLessIconRank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.firstUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.freeSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.freeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.freeSkillsNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.fullUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.barracks.Tankman", 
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

### web.web_client_api.ui.barracks.Tankman.getExtensionLessIconWithSkin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.barracks.Tankman", 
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

### web.web_client_api.ui.barracks.Tankman.getFullUserNameWithSkin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.barracks.Tankman", 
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

### web.web_client_api.ui.barracks.Tankman.getKpi

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.barracks.Tankman", 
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

### web.web_client_api.ui.barracks.Tankman.getNextLevelXpCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.barracks.Tankman", 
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

### web.web_client_api.ui.barracks.Tankman.getNextSkillXpCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.barracks.Tankman", 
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

### web.web_client_api.ui.barracks.Tankman.getPossibleSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.barracks.Tankman", 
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

### web.web_client_api.ui.barracks.Tankman.getPossibleSkillsByRole

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.barracks.Tankman", 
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

### web.web_client_api.ui.barracks.Tankman.getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.barracks.Tankman", 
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

### web.web_client_api.ui.barracks.Tankman.hasLowEfficiencyOnCurrentVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.hasNewSkill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.barracks.Tankman", 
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

### web.web_client_api.ui.barracks.Tankman.hasSkillToLearn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.barracks.Tankman", 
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

### web.web_client_api.ui.barracks.Tankman.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.iconRank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.isDismissed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.isFemale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.isInNativeTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.isInPremiumTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.isInSkin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.isInTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.isLockedByVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.barracks.Tankman", 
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

### web.web_client_api.ui.barracks.Tankman.isMaxCurrentVehicleSkillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.isMaxRoleEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.isMaxRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.isMaxSkillEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.isRestorable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.barracks.Tankman", 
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

### web.web_client_api.ui.barracks.Tankman.isSearchableByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.barracks.Tankman", 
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

### web.web_client_api.ui.barracks.Tankman.isSearchableBySkinName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.barracks.Tankman", 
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

### web.web_client_api.ui.barracks.Tankman.isUntrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.itemTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.lastUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.loreDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.maxSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.nationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.nativeTankRealRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.newBonusSkillsCountByRole

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.newFreeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.newSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.rankUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.realRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.rebuildSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.barracks.Tankman", 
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

### web.web_client_api.ui.barracks.Tankman.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.roleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.roleUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.roles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.barracks.Tankman", 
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

### web.web_client_api.ui.barracks.Tankman.rolesInNativeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.barracks.Tankman", 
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

### web.web_client_api.ui.barracks.Tankman.selectedFreeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.setBrotherhoodActivity

- Kind: method
- Signature: (self, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.barracks.Tankman", 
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

### web.web_client_api.ui.barracks.Tankman.setCombinedRoles

- Kind: method
- Signature: (self, combinedRoles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.barracks.Tankman", 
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

### web.web_client_api.ui.barracks.Tankman.skillAlreadyLearned

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.barracks.Tankman", 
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

### web.web_client_api.ui.barracks.Tankman.skillIsInProgress

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.barracks.Tankman", 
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

### web.web_client_api.ui.barracks.Tankman.skillRoles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.skills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.skillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.skillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.skillsEfficiencyXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.skillsInProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.skillsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.skillsMap

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.skin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.skinID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.updateBonusesFromVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.ui.barracks.Tankman", 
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

### web.web_client_api.ui.barracks.Tankman.vehicleBonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.vehicleDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.vehicleInvID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.vehicleNativeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.vehicleNativeType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.Tankman.vehicleSlotIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.barracks.Tankman"
}

### web.web_client_api.ui.barracks.W2CSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

### web.web_client_api.ui.barracks.WebCommandException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### web.web_client_api.ui.barracks._ALL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### web.web_client_api.ui.barracks._BarracksTabSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "location", 
    "role", 
    "tank_type"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.ui.barracks._isOverParam

- Kind: function
- Signature: (data, field)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "data", 
      "field"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/ui/barracks.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ui.barracks._isValidParam

- Kind: function
- Signature: (data, paramName, checkList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "data", 
      "paramName", 
      "checkList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/ui/barracks.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ui.barracks._isValidTankType

- Kind: function
- Signature: (_, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "_", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/ui/barracks.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ui.barracks._isValidTankmanLocation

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

### web.web_client_api.ui.barracks._isValidTankmanRole

- Kind: function
- Signature: (_, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "_", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/ui/barracks.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ui.barracks._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### web.web_client_api.ui.barracks._makeCriteria

- Kind: function
- Signature: (intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/ui/barracks.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.ui.barracks.basestring

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Type basestring cannot be instantiated; it is the base for str and unicode.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.ui.barracks.first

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

### web.web_client_api.ui.barracks.parseIntCompactDescr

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

### web.web_client_api.ui.barracks.w2c

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "schema", 
      "name", 
      "finiHandlerName"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 515, 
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

- web.web_client_api.ui.barracks.BARRACKS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.barracks.BarracksWebApiMixin — DECLARES_METHOD → web.web_client_api.ui.barracks.BarracksWebApiMixin.openBarracks (Runtime class dictionary)
- web.web_client_api.ui.barracks.BarracksWebApiMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.barracks.Field — DECLARES_METHOD → web.web_client_api.ui.barracks.Field.hasType (Runtime class dictionary)
- web.web_client_api.ui.barracks.Field — DECLARES_METHOD → web.web_client_api.ui.barracks.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.ui.barracks.Field — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.barracks.IItemsCache — DECLARES_METHOD → web.web_client_api.ui.barracks.IItemsCache.fini (Runtime class dictionary)
- web.web_client_api.ui.barracks.IItemsCache — DECLARES_METHOD → web.web_client_api.ui.barracks.IItemsCache.init (Runtime class dictionary)
- web.web_client_api.ui.barracks.IItemsCache — DECLARES_METHOD → web.web_client_api.ui.barracks.IItemsCache.onDisconnected (Runtime class dictionary)
- web.web_client_api.ui.barracks.IItemsCache — DECLARES_METHOD → web.web_client_api.ui.barracks.IItemsCache.update (Runtime class dictionary)
- web.web_client_api.ui.barracks.IItemsCache — DECLARES_PROPERTY → web.web_client_api.ui.barracks.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- web.web_client_api.ui.barracks.IItemsCache — DECLARES_PROPERTY → web.web_client_api.ui.barracks.IItemsCache.items (Runtime property descriptor)
- web.web_client_api.ui.barracks.IItemsCache — DECLARES_PROPERTY → web.web_client_api.ui.barracks.IItemsCache.waitForSync (Runtime property descriptor)
- web.web_client_api.ui.barracks.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- web.web_client_api.ui.barracks.REQ_CRITERIA — DECLARES_METHOD → web.web_client_api.ui.barracks.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- web.web_client_api.ui.barracks.REQ_CRITERIA — DECLARES_METHOD → web.web_client_api.ui.barracks.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- web.web_client_api.ui.barracks.REQ_CRITERIA — DECLARES_METHOD → web.web_client_api.ui.barracks.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- web.web_client_api.ui.barracks.REQ_CRITERIA — DECLARES_METHOD → web.web_client_api.ui.barracks.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- web.web_client_api.ui.barracks.REQ_CRITERIA — DECLARES_METHOD → web.web_client_api.ui.barracks.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- web.web_client_api.ui.barracks.REQ_CRITERIA — DECLARES_METHOD → web.web_client_api.ui.barracks.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- web.web_client_api.ui.barracks.REQ_CRITERIA — DECLARES_METHOD → web.web_client_api.ui.barracks.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- web.web_client_api.ui.barracks.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.barracks.TManLocation — INHERITS → web.web_client_api.common._Enum (Runtime class __bases__)
- web.web_client_api.ui.barracks.Tankman — DECLARES_METHOD → web.web_client_api.ui.barracks.Tankman._Tankman__packSkill (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman — DECLARES_METHOD → web.web_client_api.ui.barracks.Tankman._buildSkills (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman — DECLARES_METHOD → web.web_client_api.ui.barracks.Tankman._buildSkillsMap (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman — DECLARES_METHOD → web.web_client_api.ui.barracks.Tankman._compare (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman — DECLARES_METHOD → web.web_client_api.ui.barracks.Tankman._equippedSkinID (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman — DECLARES_METHOD → web.web_client_api.ui.barracks.Tankman.allSkillsLearned (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman — DECLARES_METHOD → web.web_client_api.ui.barracks.Tankman.availableSkills (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman — DECLARES_METHOD → web.web_client_api.ui.barracks.Tankman.bonusRoles (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman — DECLARES_METHOD → web.web_client_api.ui.barracks.Tankman.brotherhoodIsActive (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman — DECLARES_METHOD → web.web_client_api.ui.barracks.Tankman.buildBonusSkills (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman — DECLARES_METHOD → web.web_client_api.ui.barracks.Tankman.canHaveBoosterBonus (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman — DECLARES_METHOD → web.web_client_api.ui.barracks.Tankman.canLearnSkills (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman — DECLARES_METHOD → web.web_client_api.ui.barracks.Tankman.getDescription (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman — DECLARES_METHOD → web.web_client_api.ui.barracks.Tankman.getExtensionLessIconWithSkin (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman — DECLARES_METHOD → web.web_client_api.ui.barracks.Tankman.getFullUserNameWithSkin (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman — DECLARES_METHOD → web.web_client_api.ui.barracks.Tankman.getKpi (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman — DECLARES_METHOD → web.web_client_api.ui.barracks.Tankman.getNextLevelXpCost (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman — DECLARES_METHOD → web.web_client_api.ui.barracks.Tankman.getNextSkillXpCost (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman — DECLARES_METHOD → web.web_client_api.ui.barracks.Tankman.getPossibleSkills (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman — DECLARES_METHOD → web.web_client_api.ui.barracks.Tankman.getPossibleSkillsByRole (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman — DECLARES_METHOD → web.web_client_api.ui.barracks.Tankman.getVehicle (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman — DECLARES_METHOD → web.web_client_api.ui.barracks.Tankman.hasNewSkill (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman — DECLARES_METHOD → web.web_client_api.ui.barracks.Tankman.hasSkillToLearn (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman — DECLARES_METHOD → web.web_client_api.ui.barracks.Tankman.isLockedByVehicle (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman — DECLARES_METHOD → web.web_client_api.ui.barracks.Tankman.isRestorable (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman — DECLARES_METHOD → web.web_client_api.ui.barracks.Tankman.isSearchableByName (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman — DECLARES_METHOD → web.web_client_api.ui.barracks.Tankman.isSearchableBySkinName (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman — DECLARES_METHOD → web.web_client_api.ui.barracks.Tankman.rebuildSkills (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman — DECLARES_METHOD → web.web_client_api.ui.barracks.Tankman.roles (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman — DECLARES_METHOD → web.web_client_api.ui.barracks.Tankman.rolesInNativeVehicle (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman — DECLARES_METHOD → web.web_client_api.ui.barracks.Tankman.setBrotherhoodActivity (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman — DECLARES_METHOD → web.web_client_api.ui.barracks.Tankman.setCombinedRoles (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman — DECLARES_METHOD → web.web_client_api.ui.barracks.Tankman.skillAlreadyLearned (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman — DECLARES_METHOD → web.web_client_api.ui.barracks.Tankman.skillIsInProgress (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman — DECLARES_METHOD → web.web_client_api.ui.barracks.Tankman.updateBonusesFromVehicle (Runtime class dictionary)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.bigIconDynAccessorWithSkin (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.bonusSkills (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.bonusSkillsCount (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.bonusSkillsCountByRole (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.bonusSkillsLevels (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.bonusSlotsLevels (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.canUseSkillsInCurrentVehicle (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.combinedRoles (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.crewLevelIncrease (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.currentVehicleSkillsEfficiency (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.descriptor (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.dismissedAt (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.earnedSkills (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.earnedSkillsCount (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.efficiencyRoleLevel (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.extensionLessIcon (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.extensionLessIconRank (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.firstUserName (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.freeSkills (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.freeSkillsCount (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.freeSkillsNames (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.fullUserName (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.hasLowEfficiencyOnCurrentVehicle (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.icon (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.iconRank (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.invID (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.isDismissed (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.isFemale (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.isInNativeTank (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.isInPremiumTank (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.isInSkin (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.isInTank (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.isMaxCurrentVehicleSkillsEfficiency (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.isMaxRoleEfficiency (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.isMaxRoleLevel (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.isMaxSkillEfficiency (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.isUntrained (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.itemTypeID (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.itemTypeName (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.lastUserName (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.loreDescription (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.maxSkillsCount (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.nationID (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.nativeTankRealRoleLevel (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.newBonusSkillsCountByRole (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.newFreeSkillsCount (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.newSkillsCount (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.rankUserName (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.realRoleLevel (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.role (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.roleLevel (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.roleUserName (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.selectedFreeSkillsCount (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.skillRoles (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.skills (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.skillsCount (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.skillsEfficiency (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.skillsEfficiencyXP (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.skillsInProgress (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.skillsLevels (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.skillsMap (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.skin (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.skinID (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.vehicleBonuses (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.vehicleDescr (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.vehicleInvID (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.vehicleNativeDescr (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.vehicleNativeType (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — DECLARES_PROPERTY → web.web_client_api.ui.barracks.Tankman.vehicleSlotIdx (Runtime property descriptor)
- web.web_client_api.ui.barracks.Tankman — INHERITS → gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- web.web_client_api.ui.barracks.W2CSchema — INHERITS → web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.ui.barracks.WebCommandException — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- web.web_client_api.ui.barracks._BarracksTabSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.barracks.basestring — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.barracks — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- web.web_client_api.ui.barracks — EXPOSES_RUNTIME_INSTANCE → items.ITEM_TYPES (Instance found in module global namespace)
- web.web_client_api.ui.barracks — IMPORTS → gui.shared.event_dispatcher (Runtime module namespace reference)
- web.web_client_api.ui.barracks — IMPORTS → helpers.dependency (Runtime module namespace reference)
- web.web_client_api.ui.barracks — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:44Z | runtime_introspection | Read-only REPL inventory: 145 symbols and 137 relationships.
