# gui.impl.lobby.crew.tooltips.tankman_tooltip runtime API

- Module: gui.impl.lobby.crew.tooltips.tankman_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:57:14Z
- Symbols: 221
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.tooltips.tankman_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "BROTHERHOOD_SKILL_NAME", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "ISpecialSoundCtrl", 
    "R", 
    "REQ_CRITERIA", 
    "SPECIAL_CREW_TAG", 
    "Tankman", 
    "TankmanTooltip", 
    "TankmanTooltipModel", 
    "TankmanTooltipModifierModel", 
    "TooltipConstants", 
    "ViewImpl", 
    "ViewSettings", 
    "backport", 
    "dependency", 
    "fillVehicleInfo", 
    "getSpecialVoiceTag", 
    "getTankmanSkill", 
    "getTankmenWithTag", 
    "isWitchesCrew", 
    "setTankmanRestoreInfo", 
    "tankmenGroupHasRole", 
    "time_utils"
  ]
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.BROTHERHOOD_SKILL_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.GUI_ITEM_TYPE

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

### gui.impl.lobby.crew.tooltips.tankman_tooltip.IItemsCache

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

### gui.impl.lobby.crew.tooltips.tankman_tooltip.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.IItemsCache"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.ISpecialSoundCtrl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "arenaMusicSetup", 
    "checkTagForSpecialVoice", 
    "getVoiceoverByTankmanTagOrVehicle", 
    "getVoiceoverSpecialModesByTag", 
    "setPlayerVehicle", 
    "specialVoice"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.ISpecialSoundCtrl.arenaMusicSetup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.ISpecialSoundCtrl"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.ISpecialSoundCtrl.checkTagForSpecialVoice

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.ISpecialSoundCtrl"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.ISpecialSoundCtrl.getVoiceoverByTankmanTagOrVehicle

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.ISpecialSoundCtrl"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.ISpecialSoundCtrl.getVoiceoverSpecialModesByTag

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.ISpecialSoundCtrl"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.ISpecialSoundCtrl.setPlayerVehicle

- Kind: method
- Signature: (self, vehiclePublicInfo, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.ISpecialSoundCtrl"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.ISpecialSoundCtrl.specialVoice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.ISpecialSoundCtrl"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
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

### gui.impl.lobby.crew.tooltips.tankman_tooltip.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.REQ_CRITERIA"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.REQ_CRITERIA"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.REQ_CRITERIA"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.REQ_CRITERIA"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.REQ_CRITERIA"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.REQ_CRITERIA"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.REQ_CRITERIA"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.SPECIAL_CREW_TAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "ALL", 
    "DARJEELING_CREW", 
    "HIPPO_CREW", 
    "HW25_CREW", 
    "HW25_CREW_CN", 
    "LEOPON_CREW", 
    "MIHO", 
    "MIKA_CREW", 
    "OFFSPRING", 
    "SABATON", 
    "WITCHES_CREW", 
    "YHA"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman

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

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman._Tankman__packSkill

- Kind: method
- Signature: (self, skillItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman._buildSkills

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman._buildSkillsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman._equippedSkinID

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.allSkillsLearned

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.availableSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.bigIconDynAccessorWithSkin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.bonusRoles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.bonusSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.bonusSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.bonusSkillsCountByRole

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.bonusSkillsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.bonusSlotsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.brotherhoodIsActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.buildBonusSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.canHaveBoosterBonus

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.canLearnSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.canUseSkillsInCurrentVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.combinedRoles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.crewLevelIncrease

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.currentVehicleSkillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.descriptor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.dismissedAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.earnedSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.earnedSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.efficiencyRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.extensionLessIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.extensionLessIconRank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.firstUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.freeSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.freeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.freeSkillsNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.fullUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.getExtensionLessIconWithSkin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.getFullUserNameWithSkin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.getKpi

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.getNextLevelXpCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.getNextSkillXpCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.getPossibleSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.getPossibleSkillsByRole

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.hasLowEfficiencyOnCurrentVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.hasNewSkill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.hasSkillToLearn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.iconRank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.isDismissed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.isFemale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.isInNativeTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.isInPremiumTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.isInSkin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.isInTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.isLockedByVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.isMaxCurrentVehicleSkillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.isMaxRoleEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.isMaxRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.isMaxSkillEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.isRestorable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.isSearchableByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.isSearchableBySkinName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.isUntrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.itemTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.lastUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.loreDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.maxSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.nationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.nativeTankRealRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.newBonusSkillsCountByRole

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.newFreeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.newSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.rankUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.realRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.rebuildSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.roleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.roleUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.roles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.rolesInNativeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.selectedFreeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.setBrotherhoodActivity

- Kind: method
- Signature: (self, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.setCombinedRoles

- Kind: method
- Signature: (self, combinedRoles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.skillAlreadyLearned

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.skillIsInProgress

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.skillRoles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.skills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.skillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.skillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.skillsEfficiencyXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.skillsInProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.skillsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.skillsMap

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.skin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.skinID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.updateBonusesFromVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.vehicleBonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.vehicleDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.vehicleInvID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.vehicleNativeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.vehicleNativeType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.vehicleSlotIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_TankmanTooltip__addModifier", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillModel", 
    "_onLoading", 
    "_setBonuses", 
    "_setVoiceoverReason", 
    "_specialSounds", 
    "isCalledFromCrewWidget", 
    "itemsCache", 
    "tankmanID", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltip._TankmanTooltip__addModifier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltip"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltip._fillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltip"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltip"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltip._setBonuses

- Kind: method
- Signature: (self, vm, tankman, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltip"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltip._setVoiceoverReason

- Kind: method
- Signature: (self, vm, tankman, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltip"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltip"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "_initialize", 
    "currentVehicle", 
    "getCommanderFeatures", 
    "getCommanderFeaturesType", 
    "getConsumables", 
    "getConsumablesType", 
    "getCurrentVehicleType", 
    "getFinalEfficiencyValue", 
    "getFullName", 
    "getHasFreeRestore", 
    "getIsDismissed", 
    "getIsFemale", 
    "getIsInfoAdvanced", 
    "getNativeVehicleType", 
    "getPerks", 
    "getPerksType", 
    "getRankIcon", 
    "getRankUserName", 
    "getRestoreInfoType", 
    "getRole", 
    "getSecondsLeftToRestore", 
    "getSkillsEfficiency", 
    "getVoiceoverReason", 
    "nativeVehicle", 
    "restoreInfo", 
    "setCommanderFeatures", 
    "setConsumables", 
    "setFinalEfficiencyValue", 
    "setFullName", 
    "setHasFreeRestore", 
    "setIsDismissed", 
    "setIsFemale", 
    "setIsInfoAdvanced", 
    "setPerks", 
    "setRankIcon", 
    "setRankUserName", 
    "setRole", 
    "setSecondsLeftToRestore", 
    "setSkillsEfficiency", 
    "setVoiceoverReason"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.currentVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.getCommanderFeatures

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.getCommanderFeaturesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.getConsumables

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.getConsumablesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.getCurrentVehicleType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.getFinalEfficiencyValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.getFullName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.getHasFreeRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.getIsDismissed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.getIsFemale

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.getIsInfoAdvanced

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.getNativeVehicleType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.getPerks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.getPerksType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.getRankIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.getRankUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.getRestoreInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.getRole

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.getSecondsLeftToRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.getSkillsEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.getVoiceoverReason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.nativeVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.restoreInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.setCommanderFeatures

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.setConsumables

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.setFinalEfficiencyValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.setFullName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.setHasFreeRestore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.setIsDismissed

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.setIsFemale

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.setIsInfoAdvanced

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.setPerks

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.setRankIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.setRankUserName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.setRole

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.setSecondsLeftToRestore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.setSkillsEfficiency

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.setVoiceoverReason

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModifierModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getDescription", 
    "getIcon", 
    "getTitle", 
    "getValue", 
    "setDescription", 
    "setIcon", 
    "setTitle", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModifierModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModifierModel"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModifierModel.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModifierModel"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModifierModel.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModifierModel"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModifierModel.getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModifierModel"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModifierModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModifierModel"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModifierModel.setDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModifierModel"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModifierModel.setIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModifierModel"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModifierModel.setTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModifierModel"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModifierModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModifierModel"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TooltipConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ACHIEVEMENT", 
    "COMMANDER_BONUS", 
    "CREW_SKILL_UNTRAINED", 
    "DIRECTIVE", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_FULLY_TRAINED", 
    "SKILL", 
    "SKILLS_EFFICIENCY", 
    "SKILL_ALT", 
    "SKIN", 
    "TANKMAN", 
    "TANKMAN_NOT_RECRUITED", 
    "UNIQUE_VOICEOVER_WITCHES", 
    "VEHICLE_CREW_MEMBER_IN_HANGAR", 
    "VEHICLE_PREVIEW_CREW_MEMBER", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.TooltipConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.TooltipConstants"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewSettings"
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.fillVehicleInfo

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.getSpecialVoiceTag

- Kind: function
- Signature: (tankman, specialSoundCtrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.getTankmanSkill

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.getTankmenWithTag

- Kind: function
- Signature: (nationID, isPremium, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.isWitchesCrew

- Kind: function
- Signature: (tankmanDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.setTankmanRestoreInfo

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.tooltips.tankman_tooltip.tankmenGroupHasRole

- Kind: function
- Signature: (nationID, groupID, isPremium, role)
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

- gui.impl.lobby.crew.tooltips.tankman_tooltip.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.ISpecialSoundCtrl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.ISpecialSoundCtrl.checkTagForSpecialVoice (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.ISpecialSoundCtrl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.ISpecialSoundCtrl.getVoiceoverByTankmanTagOrVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.ISpecialSoundCtrl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.ISpecialSoundCtrl.getVoiceoverSpecialModesByTag (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.ISpecialSoundCtrl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.ISpecialSoundCtrl.setPlayerVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.ISpecialSoundCtrl — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.ISpecialSoundCtrl.arenaMusicSetup (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.ISpecialSoundCtrl — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.ISpecialSoundCtrl.specialVoice (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.ISpecialSoundCtrl — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.REQ_CRITERIA — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.SPECIAL_CREW_TAG — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.getCommanderFeatures (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.getCommanderFeaturesType (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.getConsumables (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.getConsumablesType (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.getCurrentVehicleType (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.getFinalEfficiencyValue (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.getFullName (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.getHasFreeRestore (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.getIsDismissed (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.getIsFemale (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.getIsInfoAdvanced (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.getNativeVehicleType (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.getPerks (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.getPerksType (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.getRankIcon (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.getRankUserName (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.getRestoreInfoType (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.getRole (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.getSecondsLeftToRestore (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.getSkillsEfficiency (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.getVoiceoverReason (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.setCommanderFeatures (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.setConsumables (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.setFinalEfficiencyValue (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.setFullName (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.setHasFreeRestore (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.setIsDismissed (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.setIsFemale (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.setIsInfoAdvanced (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.setPerks (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.setRankIcon (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.setRankUserName (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.setRole (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.setSecondsLeftToRestore (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.setSkillsEfficiency (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.setVoiceoverReason (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.currentVehicle (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.nativeVehicle (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel.restoreInfo (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModifierModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModifierModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModifierModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModifierModel.getDescription (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModifierModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModifierModel.getIcon (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModifierModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModifierModel.getTitle (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModifierModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModifierModel.getValue (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModifierModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModifierModel.setDescription (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModifierModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModifierModel.setIcon (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModifierModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModifierModel.setTitle (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModifierModel — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModifierModel.setValue (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltipModifierModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltip — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltip._TankmanTooltip__addModifier (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltip — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltip._fillModel (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltip — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltip — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltip._setBonuses (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltip — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltip._setVoiceoverReason (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltip — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TankmanTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman._Tankman__packSkill (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman._buildSkills (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman._buildSkillsMap (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman._compare (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman._equippedSkinID (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.allSkillsLearned (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.availableSkills (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.bonusRoles (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.brotherhoodIsActive (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.buildBonusSkills (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.canHaveBoosterBonus (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.canLearnSkills (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.getDescription (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.getExtensionLessIconWithSkin (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.getFullUserNameWithSkin (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.getKpi (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.getNextLevelXpCost (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.getNextSkillXpCost (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.getPossibleSkills (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.getPossibleSkillsByRole (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.getVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.hasNewSkill (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.hasSkillToLearn (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.isLockedByVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.isRestorable (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.isSearchableByName (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.isSearchableBySkinName (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.rebuildSkills (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.roles (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.rolesInNativeVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.setBrotherhoodActivity (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.setCombinedRoles (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.skillAlreadyLearned (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.skillIsInProgress (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.updateBonusesFromVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.bigIconDynAccessorWithSkin (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.bonusSkills (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.bonusSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.bonusSkillsCountByRole (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.bonusSkillsLevels (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.bonusSlotsLevels (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.canUseSkillsInCurrentVehicle (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.combinedRoles (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.crewLevelIncrease (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.currentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.descriptor (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.dismissedAt (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.earnedSkills (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.earnedSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.efficiencyRoleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.extensionLessIcon (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.extensionLessIconRank (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.firstUserName (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.freeSkills (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.freeSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.freeSkillsNames (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.fullUserName (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.hasLowEfficiencyOnCurrentVehicle (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.icon (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.iconRank (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.invID (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.isDismissed (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.isFemale (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.isInNativeTank (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.isInPremiumTank (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.isInSkin (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.isInTank (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.isMaxCurrentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.isMaxRoleEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.isMaxRoleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.isMaxSkillEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.isUntrained (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.itemTypeID (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.itemTypeName (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.lastUserName (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.loreDescription (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.maxSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.nationID (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.nativeTankRealRoleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.newBonusSkillsCountByRole (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.newFreeSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.newSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.rankUserName (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.realRoleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.role (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.roleLevel (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.roleUserName (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.selectedFreeSkillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.skillRoles (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.skills (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.skillsCount (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.skillsEfficiency (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.skillsEfficiencyXP (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.skillsInProgress (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.skillsLevels (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.skillsMap (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.skin (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.skinID (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.vehicleBonuses (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.vehicleDescr (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.vehicleInvID (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.vehicleNativeDescr (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.vehicleNativeType (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman.vehicleSlotIdx (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.Tankman — INHERITS → gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TooltipConstants — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.TooltipConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.TooltipConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewSettings — DECLARES_METHOD → gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.tankman_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.tankman_tooltip — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.crew.tooltips.tankman_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.crew.tooltips.tankman_tooltip — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:57:14Z | runtime_introspection | Read-only REPL inventory: 221 symbols and 217 relationships.
