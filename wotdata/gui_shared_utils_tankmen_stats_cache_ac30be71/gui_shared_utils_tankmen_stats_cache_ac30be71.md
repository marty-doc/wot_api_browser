# gui.shared.utils.tankmen_stats_cache runtime API

- Module: gui.shared.utils.tankmen_stats_cache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:49Z
- Symbols: 149
- Resources: 0

## Runtime symbols

### gui.shared.utils.tankmen_stats_cache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "LOCK_REASON", 
    "LOG_DEBUG_DEV", 
    "Tankman", 
    "TankmenStatsCache", 
    "_JunkComponent", 
    "_ResetFillComponent", 
    "_TankmanContext", 
    "absolute_import", 
    "crew_junk_convert_helper", 
    "dependency", 
    "vehicles", 
    "viewvalues"
  ]
}

### gui.shared.utils.tankmen_stats_cache.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.shared.utils.tankmen_stats_cache.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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

### gui.shared.utils.tankmen_stats_cache.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.IItemsCache"
}

### gui.shared.utils.tankmen_stats_cache.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.IItemsCache"
}

### gui.shared.utils.tankmen_stats_cache.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.IItemsCache"
}

### gui.shared.utils.tankmen_stats_cache.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.IItemsCache"
}

### gui.shared.utils.tankmen_stats_cache.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.IItemsCache"
}

### gui.shared.utils.tankmen_stats_cache.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.IItemsCache"
}

### gui.shared.utils.tankmen_stats_cache.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.IItemsCache"
}

### gui.shared.utils.tankmen_stats_cache.LOCK_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ANY_MASK", 
    "BREAKER", 
    "IN_QUEUE", 
    "NONE", 
    "ON_ARENA", 
    "PREBATTLE", 
    "UNIT"
  ], 
  "bases": []
}

### gui.shared.utils.tankmen_stats_cache.LOG_DEBUG_DEV

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.tankmen_stats_cache.Tankman

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 136, 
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

### gui.shared.utils.tankmen_stats_cache.Tankman._Tankman__packSkill

- Kind: method
- Signature: (self, skillItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman._buildSkills

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman._buildSkillsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman._equippedSkinID

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.allSkillsLearned

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.availableSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.bigIconDynAccessorWithSkin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.bonusRoles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.bonusSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.bonusSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.bonusSkillsCountByRole

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.bonusSkillsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.bonusSlotsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.brotherhoodIsActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.buildBonusSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.canHaveBoosterBonus

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.canLearnSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.canUseSkillsInCurrentVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.combinedRoles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.crewLevelIncrease

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.currentVehicleSkillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.descriptor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.dismissedAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.earnedSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.earnedSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.efficiencyRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.extensionLessIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.extensionLessIconRank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.firstUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.freeSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.freeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.freeSkillsNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.fullUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.getExtensionLessIconWithSkin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.getFullUserNameWithSkin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.getKpi

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.getNextLevelXpCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.getNextSkillXpCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.getPossibleSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.getPossibleSkillsByRole

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.hasLowEfficiencyOnCurrentVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.hasNewSkill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.hasSkillToLearn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.iconRank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.isDismissed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.isFemale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.isInNativeTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.isInPremiumTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.isInSkin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.isInTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.isLockedByVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.isMaxCurrentVehicleSkillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.isMaxRoleEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.isMaxRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.isMaxSkillEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.isRestorable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.isSearchableByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.isSearchableBySkinName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.isUntrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.itemTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.lastUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.loreDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.maxSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.nationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.nativeTankRealRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.newBonusSkillsCountByRole

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.newFreeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.newSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.rankUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.realRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.rebuildSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.roleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.roleUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.roles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.rolesInNativeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.selectedFreeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.setBrotherhoodActivity

- Kind: method
- Signature: (self, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.setCombinedRoles

- Kind: method
- Signature: (self, combinedRoles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.skillAlreadyLearned

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.skillIsInProgress

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.skillRoles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.skills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.skillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.skillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.skillsEfficiencyXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.skillsInProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.skillsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.skillsMap

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.skin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.skinID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.updateBonusesFromVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.vehicleBonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.vehicleDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.vehicleInvID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.vehicleNativeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.vehicleNativeType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.Tankman.vehicleSlotIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.tankmen_stats_cache.Tankman"
}

### gui.shared.utils.tankmen_stats_cache.TankmenStatsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_reset", 
    "hasAnyTmanForFill", 
    "hasAnyTmanForReset", 
    "hasJunkTankman", 
    "itemsCache", 
    "setNeedUpdate", 
    "setResetFillEnabled", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.tankmen_stats_cache.TankmenStatsCache._reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.TankmenStatsCache"
}

### gui.shared.utils.tankmen_stats_cache.TankmenStatsCache.hasAnyTmanForFill

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.TankmenStatsCache"
}

### gui.shared.utils.tankmen_stats_cache.TankmenStatsCache.hasAnyTmanForReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.TankmenStatsCache"
}

### gui.shared.utils.tankmen_stats_cache.TankmenStatsCache.hasJunkTankman

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.TankmenStatsCache"
}

### gui.shared.utils.tankmen_stats_cache.TankmenStatsCache.setNeedUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.TankmenStatsCache"
}

### gui.shared.utils.tankmen_stats_cache.TankmenStatsCache.setResetFillEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.TankmenStatsCache"
}

### gui.shared.utils.tankmen_stats_cache.TankmenStatsCache.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache.TankmenStatsCache"
}

### gui.shared.utils.tankmen_stats_cache._JunkComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "checkTankman", 
    "hasJunkTankman", 
    "isComplete", 
    "reset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.tankmen_stats_cache._JunkComponent.checkTankman

- Kind: method
- Signature: (self, tmanCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache._JunkComponent"
}

### gui.shared.utils.tankmen_stats_cache._JunkComponent.hasJunkTankman

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache._JunkComponent"
}

### gui.shared.utils.tankmen_stats_cache._JunkComponent.isComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache._JunkComponent"
}

### gui.shared.utils.tankmen_stats_cache._JunkComponent.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache._JunkComponent"
}

### gui.shared.utils.tankmen_stats_cache._ResetFillComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_canFill", 
    "_canReset", 
    "checkTankman", 
    "hasAnyTmanForFill", 
    "hasAnyTmanForReset", 
    "isComplete", 
    "reset", 
    "setEnabled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.tankmen_stats_cache._ResetFillComponent._canFill

- Kind: method
- Signature: (tmanCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache._ResetFillComponent"
}

### gui.shared.utils.tankmen_stats_cache._ResetFillComponent._canReset

- Kind: method
- Signature: (tmanCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache._ResetFillComponent"
}

### gui.shared.utils.tankmen_stats_cache._ResetFillComponent.checkTankman

- Kind: method
- Signature: (self, tmanCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache._ResetFillComponent"
}

### gui.shared.utils.tankmen_stats_cache._ResetFillComponent.hasAnyTmanForFill

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache._ResetFillComponent"
}

### gui.shared.utils.tankmen_stats_cache._ResetFillComponent.hasAnyTmanForReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache._ResetFillComponent"
}

### gui.shared.utils.tankmen_stats_cache._ResetFillComponent.isComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache._ResetFillComponent"
}

### gui.shared.utils.tankmen_stats_cache._ResetFillComponent.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache._ResetFillComponent"
}

### gui.shared.utils.tankmen_stats_cache._ResetFillComponent.setEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache._ResetFillComponent"
}

### gui.shared.utils.tankmen_stats_cache._TankmanContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "NOT_INITIALIZED", 
    "_isVehicleLocked", 
    "canAddAnyBonusSkill", 
    "canAddAnyMajorSkill", 
    "isJunkTankman", 
    "isLockedByVehicle", 
    "isTrashTankman", 
    "vehicleData", 
    "vehicleType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.tankmen_stats_cache._TankmanContext._isVehicleLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache._TankmanContext"
}

### gui.shared.utils.tankmen_stats_cache._TankmanContext.canAddAnyBonusSkill

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache._TankmanContext"
}

### gui.shared.utils.tankmen_stats_cache._TankmanContext.canAddAnyMajorSkill

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache._TankmanContext"
}

### gui.shared.utils.tankmen_stats_cache._TankmanContext.isJunkTankman

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache._TankmanContext"
}

### gui.shared.utils.tankmen_stats_cache._TankmanContext.isLockedByVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache._TankmanContext"
}

### gui.shared.utils.tankmen_stats_cache._TankmanContext.isTrashTankman

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache._TankmanContext"
}

### gui.shared.utils.tankmen_stats_cache._TankmanContext.vehicleData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache._TankmanContext"
}

### gui.shared.utils.tankmen_stats_cache._TankmanContext.vehicleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.tankmen_stats_cache._TankmanContext"
}

### gui.shared.utils.tankmen_stats_cache.viewvalues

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

- gui.shared.utils.tankmen_stats_cache.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.utils.tankmen_stats_cache.IItemsCache — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache.IItemsCache.fini (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.IItemsCache — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache.IItemsCache.init (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.IItemsCache — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.IItemsCache — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache.IItemsCache.update (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.IItemsCache — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.IItemsCache — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.IItemsCache.items (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.IItemsCache — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache.Tankman._Tankman__packSkill (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache.Tankman._buildSkills (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache.Tankman._buildSkillsMap (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache.Tankman._compare (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache.Tankman._equippedSkinID (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache.Tankman.allSkillsLearned (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache.Tankman.availableSkills (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache.Tankman.bonusRoles (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache.Tankman.brotherhoodIsActive (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache.Tankman.buildBonusSkills (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache.Tankman.canHaveBoosterBonus (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache.Tankman.canLearnSkills (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache.Tankman.getDescription (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache.Tankman.getExtensionLessIconWithSkin (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache.Tankman.getFullUserNameWithSkin (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache.Tankman.getKpi (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache.Tankman.getNextLevelXpCost (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache.Tankman.getNextSkillXpCost (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache.Tankman.getPossibleSkills (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache.Tankman.getPossibleSkillsByRole (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache.Tankman.getVehicle (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache.Tankman.hasNewSkill (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache.Tankman.hasSkillToLearn (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache.Tankman.isLockedByVehicle (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache.Tankman.isRestorable (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache.Tankman.isSearchableByName (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache.Tankman.isSearchableBySkinName (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache.Tankman.rebuildSkills (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache.Tankman.roles (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache.Tankman.rolesInNativeVehicle (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache.Tankman.setBrotherhoodActivity (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache.Tankman.setCombinedRoles (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache.Tankman.skillAlreadyLearned (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache.Tankman.skillIsInProgress (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache.Tankman.updateBonusesFromVehicle (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.bigIconDynAccessorWithSkin (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.bonusSkills (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.bonusSkillsCount (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.bonusSkillsCountByRole (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.bonusSkillsLevels (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.bonusSlotsLevels (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.canUseSkillsInCurrentVehicle (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.combinedRoles (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.crewLevelIncrease (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.currentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.descriptor (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.dismissedAt (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.earnedSkills (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.earnedSkillsCount (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.efficiencyRoleLevel (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.extensionLessIcon (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.extensionLessIconRank (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.firstUserName (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.freeSkills (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.freeSkillsCount (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.freeSkillsNames (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.fullUserName (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.hasLowEfficiencyOnCurrentVehicle (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.icon (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.iconRank (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.invID (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.isDismissed (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.isFemale (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.isInNativeTank (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.isInPremiumTank (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.isInSkin (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.isInTank (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.isMaxCurrentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.isMaxRoleEfficiency (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.isMaxRoleLevel (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.isMaxSkillEfficiency (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.isUntrained (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.itemTypeID (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.itemTypeName (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.lastUserName (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.loreDescription (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.maxSkillsCount (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.nationID (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.nativeTankRealRoleLevel (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.newBonusSkillsCountByRole (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.newFreeSkillsCount (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.newSkillsCount (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.rankUserName (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.realRoleLevel (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.role (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.roleLevel (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.roleUserName (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.selectedFreeSkillsCount (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.skillRoles (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.skills (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.skillsCount (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.skillsEfficiency (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.skillsEfficiencyXP (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.skillsInProgress (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.skillsLevels (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.skillsMap (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.skin (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.skinID (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.vehicleBonuses (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.vehicleDescr (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.vehicleInvID (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.vehicleNativeDescr (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.vehicleNativeType (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — DECLARES_PROPERTY → gui.shared.utils.tankmen_stats_cache.Tankman.vehicleSlotIdx (Runtime property descriptor)
- gui.shared.utils.tankmen_stats_cache.Tankman — INHERITS → gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.shared.utils.tankmen_stats_cache.TankmenStatsCache — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache.TankmenStatsCache._reset (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.TankmenStatsCache — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache.TankmenStatsCache.hasAnyTmanForFill (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.TankmenStatsCache — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache.TankmenStatsCache.hasAnyTmanForReset (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.TankmenStatsCache — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache.TankmenStatsCache.hasJunkTankman (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.TankmenStatsCache — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache.TankmenStatsCache.setNeedUpdate (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.TankmenStatsCache — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache.TankmenStatsCache.setResetFillEnabled (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.TankmenStatsCache — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache.TankmenStatsCache.update (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache.TankmenStatsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.tankmen_stats_cache._JunkComponent — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache._JunkComponent.checkTankman (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache._JunkComponent — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache._JunkComponent.hasJunkTankman (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache._JunkComponent — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache._JunkComponent.isComplete (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache._JunkComponent — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache._JunkComponent.reset (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache._JunkComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.tankmen_stats_cache._ResetFillComponent — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache._ResetFillComponent._canFill (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache._ResetFillComponent — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache._ResetFillComponent._canReset (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache._ResetFillComponent — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache._ResetFillComponent.checkTankman (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache._ResetFillComponent — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache._ResetFillComponent.hasAnyTmanForFill (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache._ResetFillComponent — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache._ResetFillComponent.hasAnyTmanForReset (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache._ResetFillComponent — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache._ResetFillComponent.isComplete (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache._ResetFillComponent — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache._ResetFillComponent.reset (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache._ResetFillComponent — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache._ResetFillComponent.setEnabled (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache._ResetFillComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.tankmen_stats_cache._TankmanContext — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache._TankmanContext._isVehicleLocked (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache._TankmanContext — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache._TankmanContext.canAddAnyBonusSkill (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache._TankmanContext — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache._TankmanContext.canAddAnyMajorSkill (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache._TankmanContext — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache._TankmanContext.isJunkTankman (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache._TankmanContext — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache._TankmanContext.isLockedByVehicle (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache._TankmanContext — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache._TankmanContext.isTrashTankman (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache._TankmanContext — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache._TankmanContext.vehicleData (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache._TankmanContext — DECLARES_METHOD → gui.shared.utils.tankmen_stats_cache._TankmanContext.vehicleType (Runtime class dictionary)
- gui.shared.utils.tankmen_stats_cache._TankmanContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.tankmen_stats_cache — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.utils.tankmen_stats_cache — IMPORTS → items.crew_junk_convert_helper (Runtime module namespace reference)
- gui.shared.utils.tankmen_stats_cache — IMPORTS → items.vehicles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:49Z | runtime_introspection | Read-only REPL inventory: 149 symbols and 148 relationships.
