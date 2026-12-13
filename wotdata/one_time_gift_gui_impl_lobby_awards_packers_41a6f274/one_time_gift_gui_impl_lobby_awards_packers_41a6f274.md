# one_time_gift.gui.impl.lobby.awards.packers runtime API

- Module: one_time_gift.gui.impl.lobby.awards.packers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:51Z
- Symbols: 388
- Resources: 0

## Runtime symbols

### one_time_gift.gui.impl.lobby.awards.packers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 70, 
  "attribute_names": [
    "AWARDS_SIZES", 
    "BACKPORT_TOOLTIP_CONTENT_ID", 
    "BonusModel", 
    "BonusUIPacker", 
    "DEFAULT_COLLECTORS_COMP_ORDER", 
    "DOSSIER_ACHIEVEMENT_POSTFIX", 
    "DOSSIER_BADGE_ICON_PREFIX", 
    "DOSSIER_BADGE_POSTFIX", 
    "DossierBonus", 
    "DossierBonusUIPacker", 
    "FittingItem", 
    "IOneTimeGiftController", 
    "ItemBonusModel", 
    "ItemBonusUIPacker", 
    "ItemsBonus", 
    "ItemsBonusFormatter", 
    "OTG_EQUIPMENT_SET_BONUS_NAME", 
    "OTG_EQUIPMENT_SET_COUNT_VAL", 
    "OTG_FREE_BRANCH_BONUS_NAME", 
    "OTG_MISSION_TOKEN_BONUS_NAME", 
    "OTG_MISSION_TOKEN_PREFIX", 
    "OneTimeGiftDossierBonusUIPacker", 
    "OneTimeGiftExtendedVehiclesBonusUIPacker", 
    "OneTimeGiftItemBonusUIPacker", 
    "OneTimeGiftSimpleVehiclesBonusUIPacker", 
    "OneTimeGiftTokensBonusUIPacker", 
    "OptionalDevice", 
    "R", 
    "TOOLTIPS_CONSTANTS", 
    "TOOLTIP_CONSTANTS", 
    "TokenBonusModel", 
    "TokenBonusUIPacker", 
    "TokensBonus", 
    "VehicleBonusModel", 
    "VehiclesBonus", 
    "VehiclesBonusUIPacker", 
    "X3CrewTokensBonus", 
    "X5BattleTokensBonus", 
    "_AdditionalCustomizationBonusUIPacker", 
    "_convertRentType", 
    "_getCollectorsCompensationOrder", 
    "_getOTGSplitBonusFunction", 
    "_logger", 
    "_splitBonuses", 
    "absolute_import", 
    "backport", 
    "composeBonuses", 
    "composeVehicleBonuses", 
    "createTooltipData", 
    "dependency", 
    "filterNonOwnedVehicles", 
    "getDefaultBonusPackersMap", 
    "getNonQuestBonuses", 
    "getOTGMixedRewardsBonusPacker", 
    "getOTGVehicleRewardsBonusPacker", 
    "getSplitBonusFunction", 
    "logging", 
    "makeTooltip", 
    "mergeBonuses", 
    "packFreeBranchBonus", 
    "removeNationFromTechName", 
    "replaceHyphenToUnderscore", 
    "splitBonuses", 
    "typing"
  ]
}

### one_time_gift.gui.impl.lobby.awards.packers.AWARDS_SIZES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BIG", 
    "S232X174", 
    "SMALL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### one_time_gift.gui.impl.lobby.awards.packers.BACKPORT_TOOLTIP_CONTENT_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### one_time_gift.gui.impl.lobby.awards.packers.BonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "getIndex", 
    "getIsCompensation", 
    "getLabel", 
    "getName", 
    "getProbability", 
    "getTooltipContentId", 
    "getTooltipId", 
    "getValue", 
    "setIndex", 
    "setIsCompensation", 
    "setLabel", 
    "setName", 
    "setProbability", 
    "setTooltipContentId", 
    "setTooltipId", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### one_time_gift.gui.impl.lobby.awards.packers.BonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.BonusModel"
}

### one_time_gift.gui.impl.lobby.awards.packers.BonusModel.getIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.BonusModel"
}

### one_time_gift.gui.impl.lobby.awards.packers.BonusModel.getIsCompensation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.BonusModel"
}

### one_time_gift.gui.impl.lobby.awards.packers.BonusModel.getLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.BonusModel"
}

### one_time_gift.gui.impl.lobby.awards.packers.BonusModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.BonusModel"
}

### one_time_gift.gui.impl.lobby.awards.packers.BonusModel.getProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.BonusModel"
}

### one_time_gift.gui.impl.lobby.awards.packers.BonusModel.getTooltipContentId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.BonusModel"
}

### one_time_gift.gui.impl.lobby.awards.packers.BonusModel.getTooltipId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.BonusModel"
}

### one_time_gift.gui.impl.lobby.awards.packers.BonusModel.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.BonusModel"
}

### one_time_gift.gui.impl.lobby.awards.packers.BonusModel.setIndex

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.BonusModel"
}

### one_time_gift.gui.impl.lobby.awards.packers.BonusModel.setIsCompensation

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.BonusModel"
}

### one_time_gift.gui.impl.lobby.awards.packers.BonusModel.setLabel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.BonusModel"
}

### one_time_gift.gui.impl.lobby.awards.packers.BonusModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.BonusModel"
}

### one_time_gift.gui.impl.lobby.awards.packers.BonusModel.setProbability

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.BonusModel"
}

### one_time_gift.gui.impl.lobby.awards.packers.BonusModel.setTooltipContentId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.BonusModel"
}

### one_time_gift.gui.impl.lobby.awards.packers.BonusModel.setTooltipId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.BonusModel"
}

### one_time_gift.gui.impl.lobby.awards.packers.BonusModel.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.BonusModel"
}

### one_time_gift.gui.impl.lobby.awards.packers.BonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_getBonusPacker", 
    "getContentId", 
    "getPackers", 
    "getToolTip", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### one_time_gift.gui.impl.lobby.awards.packers.BonusUIPacker._getBonusPacker

- Kind: method
- Signature: (self, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.BonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.BonusUIPacker.getContentId

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.BonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.BonusUIPacker.getPackers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.BonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.BonusUIPacker.getToolTip

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.BonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.BonusUIPacker.pack

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.BonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.DOSSIER_ACHIEVEMENT_POSTFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### one_time_gift.gui.impl.lobby.awards.packers.DOSSIER_BADGE_ICON_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### one_time_gift.gui.impl.lobby.awards.packers.DOSSIER_BADGE_POSTFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### one_time_gift.gui.impl.lobby.awards.packers.DossierBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_DossierBonus__getAchievementImages", 
    "_DossierBonus__getCommonAwardsVOs", 
    "_DossierBonus__getEpicBonusImages", 
    "_DossierBonus__getItems", 
    "_getWrappedBonusList", 
    "format", 
    "formattedList", 
    "getAchievements", 
    "getAchievementsFromDossier", 
    "getBadges", 
    "getRecords"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### one_time_gift.gui.impl.lobby.awards.packers.DossierBonus._DossierBonus__getAchievementImages

- Kind: method
- Signature: (self, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.DossierBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.DossierBonus._DossierBonus__getCommonAwardsVOs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.DossierBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.DossierBonus._DossierBonus__getEpicBonusImages

- Kind: method
- Signature: (self, block, record)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.DossierBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.DossierBonus._DossierBonus__getItems

- Kind: method
- Signature: (self, filterFunc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.DossierBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.DossierBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.DossierBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.DossierBonus.format

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.DossierBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.DossierBonus.formattedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.DossierBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.DossierBonus.getAchievements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.DossierBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.DossierBonus.getAchievementsFromDossier

- Kind: method
- Signature: (self, statsBlock)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.DossierBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.DossierBonus.getBadges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.DossierBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.DossierBonus.getRecords

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.DossierBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_getAchievementTooltip", 
    "_getBadgeTooltip", 
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "_packAchievements", 
    "_packBadges", 
    "_packSingleAchievement", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker._getAchievementTooltip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker._getBadgeTooltip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker._packAchievements

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker._packBadges

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker._packSingleAchievement

- Kind: method
- Signature: (cls, achievement, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker._packSingleBonus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 97, 
  "attribute_names": [
    "TARGETS", 
    "_MECHANICS_FACTORY", 
    "_buyPrices", 
    "_compare", 
    "_descriptor", 
    "_fullyConfigured", 
    "_getAltPrice", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_getShortInfoKey", 
    "_inventoryCount", 
    "_isBoughtForAltPrice", 
    "_isEnoughMoney", 
    "_isHidden", 
    "_isInitiallyUnlocked", 
    "_isUnlocked", 
    "_mayConsumeWalletResources", 
    "_mayPurchase", 
    "_rentInfo", 
    "_restoreInfo", 
    "_sellPrices", 
    "_sortByType", 
    "buyPrices", 
    "descriptor", 
    "fullDescription", 
    "fullyConfigured", 
    "getBigHighlightType", 
    "getBigOverlayType", 
    "getBonusIcon", 
    "getBuyPrice", 
    "getConflictedEquipments", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getHighlightType", 
    "getInstalledVehicles", 
    "getMechanics", 
    "getOverlayType", 
    "getParams", 
    "getRentPackage", 
    "getSellPrice", 
    "getShopIcon", 
    "getShortInfo", 
    "getTarget", 
    "icon", 
    "iconSmall", 
    "inventoryCount", 
    "isBoughtForAltPrice", 
    "isCollectible", 
    "isForSale", 
    "isHidden", 
    "isInInventory", 
    "isInOtherLayout", 
    "isInSetup", 
    "isInitiallyUnlocked", 
    "isInstalled", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isRemovable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isSecret", 
    "isUnlocked", 
    "level", 
    "longDescriptionSpecial", 
    "longUserName", 
    "mayInstall", 
    "mayObtainForMoney", 
    "mayObtainWithMoneyExchange", 
    "mayPurchase", 
    "mayPurchaseWithExchange", 
    "mayRemove", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentPrice", 
    "name", 
    "rentInfo", 
    "rentLeftTime", 
    "restoreInfo", 
    "sellPrices", 
    "shortDescription", 
    "shortDescriptionSpecial", 
    "shortUserName", 
    "userName", 
    "userType"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.GUIItem"
  ]
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem._getAltPrice

- Kind: method
- Signature: (self, buyPrice, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem._getShortInfoKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem._isEnoughMoney

- Kind: method
- Signature: (cls, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem._mayPurchase

- Kind: method
- Signature: (self, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.descriptor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.fullyConfigured

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getBigHighlightType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getBigOverlayType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getBonusIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getBuyPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getConflictedEquipments

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getExtraIconInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getHighlightType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getInstalledVehicles

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getOverlayType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getRentPackage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getSellPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getShopIcon

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getTarget

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.iconSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.inventoryCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isBoughtForAltPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isCollectible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isForSale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isInInventory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isInOtherLayout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isInSetup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isInitiallyUnlocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isInstalled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isPremiumIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isPreviewAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isRemovable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isRentPromotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isRestoreAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isRestorePossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isSecret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isUnlocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.mayInstall

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.mayObtainForMoney

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.mayObtainWithMoneyExchange

- Kind: method
- Signature: (self, money, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.mayPurchaseWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.mayRemove

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.mayRent

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.mayRestore

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.mayRestoreWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.minRentPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.rentInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.rentLeftTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.restoreInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.sellPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.shortDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.shortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.FittingItem.userType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.FittingItem"
}

### one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "canReceiveBaseOTGRewards", 
    "canReceiveWDRRewards", 
    "enterOTGStateMachine", 
    "getAvailabilityError", 
    "getBranchById", 
    "getBranchesSortedForNation", 
    "getConfig", 
    "getEndTime", 
    "getHoStartTime", 
    "getNotificationReminderTimerStart", 
    "getNotificationTriggerStart", 
    "getRemindBattlesAmount", 
    "getStartTime", 
    "getWDRShopCoins", 
    "introShown", 
    "isActive", 
    "isAdditionalRewardReceived", 
    "isBattlesReminderPending", 
    "isBranchListPurchased", 
    "isCollectorsCompensationReceived", 
    "isEnabled", 
    "isEntryPointActive", 
    "isEntryPointEnabled", 
    "isFullListBranchReceived", 
    "isLoginPopupHandled", 
    "isNewbieBranchReceived", 
    "isPlayerNewbie", 
    "isSimplifiedOtg", 
    "isWDRBranchCompensationReceived", 
    "isWDRBranchReceived", 
    "onBattleResultsCountIncrease", 
    "onEntryPointClicked", 
    "onEntryPointUpdated", 
    "onPlayerOTGStatusChanged", 
    "onRewardNotificationUpdate", 
    "onSettingsChanged", 
    "onShowInfoClicked", 
    "onViewError"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.canReceiveBaseOTGRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.canReceiveWDRRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.enterOTGStateMachine

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.getAvailabilityError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.getBranchById

- Kind: method
- Signature: (self, branchId, fromList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.getBranchesSortedForNation

- Kind: method
- Signature: (self, fromList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.getHoStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.getNotificationReminderTimerStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.getNotificationTriggerStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.getRemindBattlesAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.getWDRShopCoins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.introShown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isAdditionalRewardReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isBattlesReminderPending

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isBranchListPurchased

- Kind: method
- Signature: (self, branchListType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isCollectorsCompensationReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isEntryPointActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isEntryPointEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isFullListBranchReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isLoginPopupHandled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isNewbieBranchReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isPlayerNewbie

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isSimplifiedOtg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isWDRBranchCompensationReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isWDRBranchReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.onEntryPointClicked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.onShowInfoClicked

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.onViewError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController"
}

### one_time_gift.gui.impl.lobby.awards.packers.ItemBonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getItem", 
    "getOverlayType", 
    "setItem", 
    "setOverlayType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel"
  ]
}

### one_time_gift.gui.impl.lobby.awards.packers.ItemBonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemBonusModel"
}

### one_time_gift.gui.impl.lobby.awards.packers.ItemBonusModel.getItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemBonusModel"
}

### one_time_gift.gui.impl.lobby.awards.packers.ItemBonusModel.getOverlayType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemBonusModel"
}

### one_time_gift.gui.impl.lobby.awards.packers.ItemBonusModel.setItem

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemBonusModel"
}

### one_time_gift.gui.impl.lobby.awards.packers.ItemBonusModel.setOverlayType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemBonusModel"
}

### one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_getBonusModel", 
    "_getContentId", 
    "_getToolTip", 
    "_itemsSortFunction", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker._itemsSortFunction

- Kind: method
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_ItemsBonus__getCommonAwardsVOs", 
    "_getWrappedBonusList", 
    "format", 
    "getItems", 
    "getLightViewModelData", 
    "getList", 
    "hasIconFormat", 
    "makeItemTooltip", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus._ItemsBonus__getCommonAwardsVOs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus.format

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus.getItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus.getLightViewModelData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus.getList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus.hasIconFormat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus.makeItemTooltip

- Kind: method
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_format", 
    "_formatBonusLabel", 
    "_getHighlightIcon", 
    "_getHighlightType", 
    "_getImages", 
    "_getItems", 
    "_getOverlayIcon", 
    "_getOverlayType", 
    "_getUserName", 
    "getTooltip"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.SimpleBonusFormatter"
  ]
}

### one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter._format

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter"
}

### one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter._formatBonusLabel

- Kind: method
- Signature: (self, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter"
}

### one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter._getHighlightIcon

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter"
}

### one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter._getHighlightType

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter"
}

### one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter._getImages

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter"
}

### one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter._getItems

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter"
}

### one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter._getOverlayIcon

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter"
}

### one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter._getOverlayType

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter"
}

### one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter._getUserName

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter"
}

### one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter.getTooltip

- Kind: method
- Signature: (cls, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter"
}

### one_time_gift.gui.impl.lobby.awards.packers.OTG_EQUIPMENT_SET_BONUS_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### one_time_gift.gui.impl.lobby.awards.packers.OTG_EQUIPMENT_SET_COUNT_VAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### one_time_gift.gui.impl.lobby.awards.packers.OTG_FREE_BRANCH_BONUS_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### one_time_gift.gui.impl.lobby.awards.packers.OTG_MISSION_TOKEN_BONUS_NAME

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### one_time_gift.gui.impl.lobby.awards.packers.OTG_MISSION_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftDossierBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_OneTimeGiftDossierBonusUIPacker__applyPackMethodsInOrder", 
    "_OneTimeGiftDossierBonusUIPacker__getSortedBadges", 
    "_getBadgeTooltip", 
    "_getToolTip", 
    "_pack", 
    "_packBadges", 
    "_packSingleAchievement"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.DossierBonusUIPacker"
  ]
}

### one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftDossierBonusUIPacker._OneTimeGiftDossierBonusUIPacker__applyPackMethodsInOrder

- Kind: method
- Signature: (cls, bonus, methodMapping)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftDossierBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftDossierBonusUIPacker._OneTimeGiftDossierBonusUIPacker__getSortedBadges

- Kind: method
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftDossierBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftDossierBonusUIPacker._getBadgeTooltip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftDossierBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftDossierBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftDossierBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftDossierBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftDossierBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftDossierBonusUIPacker._packBadges

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftDossierBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftDossierBonusUIPacker._packSingleAchievement

- Kind: method
- Signature: (cls, achievement, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftDossierBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftExtendedVehiclesBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_SPECIAL_ALIAS", 
    "_packVehicleBonusModel"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.VehiclesBonusUIPacker"
  ]
}

### one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftExtendedVehiclesBonusUIPacker._packVehicleBonusModel

- Kind: method
- Signature: (cls, bonus, vehInfo, isRent, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftExtendedVehiclesBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_OneTimeGiftItemBonusUIPacker__filterBonusItems", 
    "_OneTimeGiftItemBonusUIPacker__packEquipmentSet", 
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.ItemBonusUIPacker"
  ]
}

### one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker._OneTimeGiftItemBonusUIPacker__filterBonusItems

- Kind: method
- Signature: (cls, bonus, filter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker._OneTimeGiftItemBonusUIPacker__packEquipmentSet

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker.packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftSimpleVehiclesBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getLabel"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.VehiclesBonusUIPacker"
  ]
}

### one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftSimpleVehiclesBonusUIPacker._getLabel

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftSimpleVehiclesBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_OneTimeGiftTokensBonusUIPacker__isOTGMissionsToken", 
    "_OneTimeGiftTokensBonusUIPacker__packOTGMissionsToken", 
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "_packCommon"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
  ]
}

### one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker._OneTimeGiftTokensBonusUIPacker__isOTGMissionsToken

- Kind: method
- Signature: (cls, tokenID, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker._OneTimeGiftTokensBonusUIPacker__packOTGMissionsToken

- Kind: method
- Signature: (cls, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker._packCommon

- Kind: method
- Signature: (cls, bonus, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "_GUIEmblemID", 
    "_OptionalDevice__isUpgradeable", 
    "_OptionalDevice__isUpgraded", 
    "_compare", 
    "_getShortInfo", 
    "canUseDemountKit", 
    "getBigOverlayType", 
    "getBonusIcon", 
    "getBonusOverlay", 
    "getDeconstructPrice", 
    "getGUIEmblemID", 
    "getHighlightType", 
    "getInstalledVehicles", 
    "getOverlayIconName", 
    "getOverlayType", 
    "getRemovalPrice", 
    "getUpgradePrice", 
    "hasSimilarDevicesInstalled", 
    "isDeluxe", 
    "isInOtherLayout", 
    "isInSetup", 
    "isInstalled", 
    "isModernized", 
    "isRegular", 
    "isSimilarDevice", 
    "isTrophy", 
    "isUpgradable", 
    "isUpgraded", 
    "level", 
    "mayInstall", 
    "mayPurchaseUpgrade", 
    "mayPurchaseUpgradeWithExchange", 
    "mayRemove", 
    "shortDescription"
  ], 
  "bases": [
    "gui.shared.gui_items.artefacts.RemovableDevice"
  ]
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.canUseDemountKit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.getBigOverlayType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.getBonusIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.getBonusOverlay

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.getDeconstructPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.getHighlightType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.getInstalledVehicles

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.getOverlayIconName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.getOverlayType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.getRemovalPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.getUpgradePrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.hasSimilarDevicesInstalled

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.isDeluxe

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.isInOtherLayout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.isInSetup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.isInstalled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.isModernized

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.isRegular

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.isSimilarDevice

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.isTrophy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.isUpgradable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.isUpgraded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.mayInstall

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.mayPurchaseUpgrade

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.mayPurchaseUpgradeWithExchange

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.mayRemove

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.shortDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice"
}

### one_time_gift.gui.impl.lobby.awards.packers.TOOLTIPS_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 419, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUS

### one_time_gift.gui.impl.lobby.awards.packers.TOOLTIP_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ONE_TIME_GIFT_VEHICLE_TOOLTIP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getIconBig", 
    "getIconSmall", 
    "getUserName", 
    "setIconBig", 
    "setIconSmall", 
    "setUserName"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel"
  ]
}

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel"
}

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel.getIconBig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel"
}

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel.getIconSmall

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel"
}

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel"
}

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel.setIconBig

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel"
}

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel.setIconSmall

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel"
}

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel.setUserName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel"
}

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_BATTLE_BONUS_X5_TOKEN_SOURCE", 
    "_CREW_BONUS_X3_TOKEN_SOURCE", 
    "_GOLD_MISSION_TOKEN_SOURCE", 
    "_PM_POINTS_TOKEN_SOURCE", 
    "_RANKED_TOKEN_SOURCE", 
    "_TokenBonusUIPacker__getBonusFactorTooltip", 
    "_TokenBonusUIPacker__getComplexToolTip", 
    "_TokenBonusUIPacker__getExchangeRateTooltip", 
    "_TokenBonusUIPacker__getGoldMissionTooltip", 
    "_TokenBonusUIPacker__getPMPointsTooltip", 
    "_TokenBonusUIPacker__getRankedPointToolTip", 
    "_TokenBonusUIPacker__packBonusQuestToken", 
    "_TokenBonusUIPacker__packComplexToken", 
    "_TokenBonusUIPacker__packExchangeRateToken", 
    "_TokenBonusUIPacker__packGoldMissionToken", 
    "_TokenBonusUIPacker__packRankedToken", 
    "_eventsCache", 
    "_getContentId", 
    "_getTokenBonusPackers", 
    "_getTokenBonusType", 
    "_getToolTip", 
    "_getTooltipsPackers", 
    "_isTokenForTooltipValid", 
    "_pack", 
    "_packToken"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip

- Kind: method
- Signature: (cls, complexToken, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip

- Kind: method
- Signature: (cls, _, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip

- Kind: method
- Signature: (cls, complexToken, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip

- Kind: method
- Signature: (cls, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip

- Kind: method
- Signature: (cls, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken

- Kind: method
- Signature: (cls, model, bonus, complexToken, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken

- Kind: method
- Signature: (cls, model, bonus, _, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken

- Kind: method
- Signature: (cls, model, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken

- Kind: method
- Signature: (cls, model, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._getTokenBonusPackers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._getTokenBonusType

- Kind: method
- Signature: (cls, tokenID, complexToken)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._getTooltipsPackers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._isTokenForTooltipValid

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._packToken

- Kind: method
- Signature: (cls, bonusPacker, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.TokensBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "TOKENS", 
    "_TOKEN_RECORD", 
    "formatValue", 
    "getCount", 
    "getTokens", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### one_time_gift.gui.impl.lobby.awards.packers.TokensBonus.formatValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokensBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.TokensBonus.getCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokensBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.TokensBonus.getTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokensBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.TokensBonus.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.TokensBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "getIsElite", 
    "getNation", 
    "getTechName", 
    "getVehicleLvl", 
    "getVehicleName", 
    "getVehicleRentType", 
    "getVehicleRentValue", 
    "getVehicleType", 
    "setIsElite", 
    "setNation", 
    "setTechName", 
    "setVehicleLvl", 
    "setVehicleName", 
    "setVehicleRentType", 
    "setVehicleRentValue", 
    "setVehicleType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.battle_pass.reward_item_model.RewardItemModel"
  ]
}

### one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.getIsElite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.getNation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.getTechName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.getVehicleLvl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.getVehicleName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.getVehicleRentType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.getVehicleRentValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.getVehicleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.setIsElite

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.setNation

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.setTechName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.setVehicleLvl

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.setVehicleName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.setVehicleRentType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.setVehicleRentValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.setVehicleType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "VEHICLES_BONUS", 
    "_VehiclesBonus__getCommonAwardsVOs", 
    "_VehiclesBonus__getVehicleVO", 
    "_getWrappedBonusList", 
    "checkIsCompensatedVehicle", 
    "compensation", 
    "format", 
    "formatValue", 
    "formattedList", 
    "getIcon", 
    "getIconLabel", 
    "getRentBattles", 
    "getRentCycle", 
    "getRentDays", 
    "getRentInfo", 
    "getRentSeason", 
    "getRentWins", 
    "getTmanRoleLevel", 
    "getTooltipIcon", 
    "getVehicles", 
    "getVehiclesCrewBonuses", 
    "isNonZeroCompensation", 
    "isRentVehicle", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus._VehiclesBonus__getVehicleVO

- Kind: method
- Signature: (self, vehicle, vehicleInfo, iconGetter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.checkIsCompensatedVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.compensation

- Kind: method
- Signature: (self, vehicle, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.format

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.formatValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.formattedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.getIconLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.getRentBattles

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.getRentCycle

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.getRentDays

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.getRentInfo

- Kind: method
- Signature: (self, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.getRentSeason

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.getRentWins

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.getTmanRoleLevel

- Kind: method
- Signature: (cls, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.getTooltipIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.getVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.getVehiclesCrewBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.isNonZeroCompensation

- Kind: method
- Signature: (cls, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.isRentVehicle

- Kind: method
- Signature: (self, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_SPECIAL_ALIAS", 
    "_createUIName", 
    "_getCompensation", 
    "_getContentId", 
    "_getLabel", 
    "_getRentExpiryTime", 
    "_getToolTip", 
    "_pack", 
    "_packCompensationTooltip", 
    "_packTooltip", 
    "_packTooltips", 
    "_packVehicle", 
    "_packVehicleBonusModel", 
    "_packVehicles"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._createUIName

- Kind: method
- Signature: (cls, bonus, isRent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._getCompensation

- Kind: method
- Signature: (cls, vehicle, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._getLabel

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._getRentExpiryTime

- Kind: method
- Signature: (rentDays)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._packCompensationTooltip

- Kind: method
- Signature: (cls, bonusComp, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._packTooltip

- Kind: method
- Signature: (cls, bonus, vehicle, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._packTooltips

- Kind: method
- Signature: (cls, bonus, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._packVehicle

- Kind: method
- Signature: (cls, bonus, vehInfo, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._packVehicleBonusModel

- Kind: method
- Signature: (cls, bonus, vehInfo, isRent, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._packVehicles

- Kind: method
- Signature: (cls, bonus, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_format", 
    "formatValue", 
    "getIconBySize", 
    "getIconResource", 
    "getUserName", 
    "getWrappedLootBoxesBonusList", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

### one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus._format

- Kind: method
- Signature: (self, styleSubset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus.formatValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus.getIconBySize

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus.getIconResource

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus.getWrappedLootBoxesBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_format", 
    "formatValue", 
    "getIconBySize", 
    "getIconResource", 
    "getUserName", 
    "getWrappedLootBoxesBonusList", 
    "isShowInGUI"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

### one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus._format

- Kind: method
- Signature: (self, styleSubset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus.formatValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus.getIconBySize

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus.getIconResource

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus.getWrappedLootBoxesBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus"
}

### one_time_gift.gui.impl.lobby.awards.packers._AdditionalCustomizationBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.CustomizationBonusUIPacker"
  ]
}

### one_time_gift.gui.impl.lobby.awards.packers._AdditionalCustomizationBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.awards.packers._AdditionalCustomizationBonusUIPacker"
}

### one_time_gift.gui.impl.lobby.awards.packers._convertRentType

- Kind: function
- Signature: (gpRentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### one_time_gift.gui.impl.lobby.awards.packers._getCollectorsCompensationOrder

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### one_time_gift.gui.impl.lobby.awards.packers._getOTGSplitBonusFunction

- Kind: function
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### one_time_gift.gui.impl.lobby.awards.packers._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### one_time_gift.gui.impl.lobby.awards.packers._splitBonuses

- Kind: function
- Signature: (bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### one_time_gift.gui.impl.lobby.awards.packers.composeBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### one_time_gift.gui.impl.lobby.awards.packers.composeVehicleBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### one_time_gift.gui.impl.lobby.awards.packers.createTooltipData

- Kind: function
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### one_time_gift.gui.impl.lobby.awards.packers.filterNonOwnedVehicles

- Kind: function
- Signature: (vehicleBonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### one_time_gift.gui.impl.lobby.awards.packers.getDefaultBonusPackersMap

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### one_time_gift.gui.impl.lobby.awards.packers.getNonQuestBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### one_time_gift.gui.impl.lobby.awards.packers.getOTGMixedRewardsBonusPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### one_time_gift.gui.impl.lobby.awards.packers.getOTGVehicleRewardsBonusPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### one_time_gift.gui.impl.lobby.awards.packers.getSplitBonusFunction

- Kind: function
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### one_time_gift.gui.impl.lobby.awards.packers.makeTooltip

- Kind: function
- Signature: (header=, body=, note=, attention=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### one_time_gift.gui.impl.lobby.awards.packers.mergeBonuses

- Kind: function
- Signature: (bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### one_time_gift.gui.impl.lobby.awards.packers.packFreeBranchBonus

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### one_time_gift.gui.impl.lobby.awards.packers.removeNationFromTechName

- Kind: function
- Signature: (string)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### one_time_gift.gui.impl.lobby.awards.packers.replaceHyphenToUnderscore

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### one_time_gift.gui.impl.lobby.awards.packers.splitBonuses

- Kind: function
- Signature: (bonuses)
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

- one_time_gift.gui.impl.lobby.awards.packers.AWARDS_SIZES — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.BonusModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.BonusModel._initialize (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.BonusModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.BonusModel.getIndex (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.BonusModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.BonusModel.getIsCompensation (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.BonusModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.BonusModel.getLabel (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.BonusModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.BonusModel.getName (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.BonusModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.BonusModel.getProbability (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.BonusModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.BonusModel.getTooltipContentId (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.BonusModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.BonusModel.getTooltipId (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.BonusModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.BonusModel.getValue (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.BonusModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.BonusModel.setIndex (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.BonusModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.BonusModel.setIsCompensation (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.BonusModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.BonusModel.setLabel (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.BonusModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.BonusModel.setName (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.BonusModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.BonusModel.setProbability (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.BonusModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.BonusModel.setTooltipContentId (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.BonusModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.BonusModel.setTooltipId (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.BonusModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.BonusModel.setValue (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.BonusModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.BonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.BonusUIPacker._getBonusPacker (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.BonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.BonusUIPacker.getContentId (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.BonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.BonusUIPacker.getPackers (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.BonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.BonusUIPacker.getToolTip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.BonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.BonusUIPacker.pack (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.BonusUIPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker._getAchievementTooltip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker._getBadgeTooltip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker._getContentId (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker._getToolTip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker._pack (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker._packAchievements (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker._packBadges (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker._packSingleAchievement (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker._packSingleBonus (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.DossierBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.DossierBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.DossierBonus._DossierBonus__getAchievementImages (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.DossierBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.DossierBonus._DossierBonus__getCommonAwardsVOs (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.DossierBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.DossierBonus._DossierBonus__getEpicBonusImages (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.DossierBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.DossierBonus._DossierBonus__getItems (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.DossierBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.DossierBonus._getWrappedBonusList (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.DossierBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.DossierBonus.format (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.DossierBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.DossierBonus.formattedList (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.DossierBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.DossierBonus.getAchievements (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.DossierBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.DossierBonus.getAchievementsFromDossier (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.DossierBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.DossierBonus.getBadges (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.DossierBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.DossierBonus.getRecords (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.DossierBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.FittingItem._compare (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.FittingItem._getAltPrice (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.FittingItem._getDescriptor (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.FittingItem._getShortInfo (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.FittingItem._getShortInfoKey (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.FittingItem._isEnoughMoney (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.FittingItem._mayPurchase (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.FittingItem._sortByType (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getBigHighlightType (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getBigOverlayType (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getBonusIcon (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getBuyPrice (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getConflictedEquipments (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getExtraIconInfo (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getGUIEmblemID (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getHighlightType (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getInstalledVehicles (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getMechanics (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getOverlayType (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getParams (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getRentPackage (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getSellPrice (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getShopIcon (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getShortInfo (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.getTarget (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isInOtherLayout (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isInSetup (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isInstalled (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isPreviewAllowed (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isRestoreAvailable (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isRestorePossible (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.mayInstall (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.mayObtainForMoney (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.mayObtainWithMoneyExchange (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.mayPurchase (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.mayPurchaseWithExchange (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.mayRemove (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.mayRent (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.mayRestore (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.mayRestoreWithExchange (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.buyPrices (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.descriptor (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.fullDescription (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.fullyConfigured (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.icon (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.iconSmall (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.inventoryCount (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isBoughtForAltPrice (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isCollectible (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isForSale (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isHidden (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isInInventory (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isInitiallyUnlocked (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isPremium (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isPremiumIGR (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isRemovable (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isRentPromotion (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isRentable (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isRented (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isSecret (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.isUnlocked (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.level (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.longDescriptionSpecial (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.longUserName (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.minRentPrice (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.name (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.rentInfo (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.rentLeftTime (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.restoreInfo (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.sellPrices (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.shortDescription (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.shortDescriptionSpecial (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.shortUserName (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.userName (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.FittingItem.userType (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.FittingItem — INHERITS → gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.enterOTGStateMachine (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.getAvailabilityError (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.getBranchById (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.getBranchesSortedForNation (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.getConfig (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.getEndTime (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.getHoStartTime (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.getNotificationReminderTimerStart (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.getNotificationTriggerStart (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.getRemindBattlesAmount (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.getStartTime (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.getWDRShopCoins (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isActive (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isAdditionalRewardReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isBranchListPurchased (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isCollectorsCompensationReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isEnabled (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isFullListBranchReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isNewbieBranchReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isPlayerNewbie (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isSimplifiedOtg (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isWDRBranchCompensationReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isWDRBranchReceived (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.onEntryPointClicked (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.onShowInfoClicked (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.onViewError (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.canReceiveBaseOTGRewards (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.canReceiveWDRRewards (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.introShown (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isBattlesReminderPending (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isEntryPointActive (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isEntryPointEnabled (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController.isLoginPopupHandled (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.IOneTimeGiftController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.ItemBonusModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.ItemBonusModel._initialize (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemBonusModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.ItemBonusModel.getItem (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemBonusModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.ItemBonusModel.getOverlayType (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemBonusModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.ItemBonusModel.setItem (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemBonusModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.ItemBonusModel.setOverlayType (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemBonusModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker._getBonusModel (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker._getContentId (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker._getToolTip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker._itemsSortFunction (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker._pack (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker._packSingleBonus (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter._format (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter._formatBonusLabel (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter._getHighlightIcon (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter._getHighlightType (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter._getImages (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter._getItems (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter._getOverlayIcon (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter._getOverlayType (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter._getUserName (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter.getTooltip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemsBonusFormatter — INHERITS → gui.server_events.awards_formatters.SimpleBonusFormatter (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus._ItemsBonus__getCommonAwardsVOs (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus._getWrappedBonusList (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus.format (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus.getItems (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus.getLightViewModelData (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus.getList (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus.hasIconFormat (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus.makeItemTooltip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus.wrapToItemsPack (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.ItemsBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftDossierBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftDossierBonusUIPacker._OneTimeGiftDossierBonusUIPacker__applyPackMethodsInOrder (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftDossierBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftDossierBonusUIPacker._OneTimeGiftDossierBonusUIPacker__getSortedBadges (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftDossierBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftDossierBonusUIPacker._getBadgeTooltip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftDossierBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftDossierBonusUIPacker._getToolTip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftDossierBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftDossierBonusUIPacker._pack (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftDossierBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftDossierBonusUIPacker._packBadges (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftDossierBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftDossierBonusUIPacker._packSingleAchievement (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftDossierBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.DossierBonusUIPacker (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftExtendedVehiclesBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftExtendedVehiclesBonusUIPacker._packVehicleBonusModel (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftExtendedVehiclesBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.VehiclesBonusUIPacker (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker._OneTimeGiftItemBonusUIPacker__filterBonusItems (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker._OneTimeGiftItemBonusUIPacker__packEquipmentSet (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker._getContentId (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker._getToolTip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker._pack (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker.packSingleBonus (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftItemBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.ItemBonusUIPacker (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftSimpleVehiclesBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftSimpleVehiclesBonusUIPacker._getLabel (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftSimpleVehiclesBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.VehiclesBonusUIPacker (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker._OneTimeGiftTokensBonusUIPacker__isOTGMissionsToken (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker._OneTimeGiftTokensBonusUIPacker__packOTGMissionsToken (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker._getContentId (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker._getToolTip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker._pack (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker._packCommon (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OneTimeGiftTokensBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.TokenBonusUIPacker (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice._compare (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice._getShortInfo (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.getBigOverlayType (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.getBonusIcon (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.getBonusOverlay (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.getDeconstructPrice (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.getGUIEmblemID (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.getHighlightType (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.getInstalledVehicles (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.getOverlayIconName (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.getOverlayType (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.getRemovalPrice (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.getUpgradePrice (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.hasSimilarDevicesInstalled (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.isInOtherLayout (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.isInSetup (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.isInstalled (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.isSimilarDevice (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.mayInstall (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.mayPurchaseUpgrade (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.mayPurchaseUpgradeWithExchange (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.mayRemove (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.canUseDemountKit (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.isDeluxe (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.isModernized (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.isRegular (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.isTrophy (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.isUpgradable (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.isUpgraded (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.level (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice.shortDescription (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.awards.packers.OptionalDevice — INHERITS → gui.shared.gui_items.artefacts.RemovableDevice (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.TOOLTIP_CONSTANTS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel._initialize (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel.getIconBig (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel.getIconSmall (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel.getUserName (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel.setIconBig (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel.setIconSmall (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel.setUserName (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._getContentId (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._getTokenBonusPackers (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._getTokenBonusType (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._getToolTip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._getTooltipsPackers (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._isTokenForTooltipValid (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._pack (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker._packToken (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokenBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.TokensBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.TokensBonus.formatValue (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokensBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.TokensBonus.getCount (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokensBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.TokensBonus.getTokens (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokensBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.TokensBonus.isShowInGUI (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.TokensBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel._initialize (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.getIsElite (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.getNation (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.getTechName (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.getVehicleLvl (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.getVehicleName (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.getVehicleRentType (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.getVehicleRentValue (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.getVehicleType (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.setIsElite (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.setNation (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.setTechName (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.setVehicleLvl (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.setVehicleName (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.setVehicleRentType (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.setVehicleRentValue (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel.setVehicleType (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehicleBonusModel — INHERITS → gui.impl.gen.view_models.views.lobby.battle_pass.reward_item_model.RewardItemModel (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._createUIName (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._getCompensation (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._getContentId (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._getLabel (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._getRentExpiryTime (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._getToolTip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._pack (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._packCompensationTooltip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._packTooltip (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._packTooltips (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._packVehicle (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._packVehicleBonusModel (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker._packVehicles (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus._VehiclesBonus__getVehicleVO (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus._getWrappedBonusList (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.checkIsCompensatedVehicle (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.compensation (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.format (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.formatValue (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.formattedList (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.getIcon (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.getIconLabel (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.getRentBattles (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.getRentCycle (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.getRentDays (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.getRentInfo (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.getRentSeason (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.getRentWins (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.getTmanRoleLevel (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.getTooltipIcon (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.getVehicles (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.getVehiclesCrewBonuses (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.isNonZeroCompensation (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.isRentVehicle (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus.wrapToItemsPack (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.VehiclesBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus._format (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus.formatValue (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus.getIconBySize (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus.getIconResource (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus.getUserName (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus.isShowInGUI (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.X3CrewTokensBonus — INHERITS → gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus._format (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus.formatValue (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus.getIconBySize (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus.getIconResource (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus.getUserName (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus.isShowInGUI (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers.X5BattleTokensBonus — INHERITS → gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers._AdditionalCustomizationBonusUIPacker — DECLARES_METHOD → one_time_gift.gui.impl.lobby.awards.packers._AdditionalCustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.awards.packers._AdditionalCustomizationBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.CustomizationBonusUIPacker (Runtime class __bases__)
- one_time_gift.gui.impl.lobby.awards.packers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- one_time_gift.gui.impl.lobby.awards.packers — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- one_time_gift.gui.impl.lobby.awards.packers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- one_time_gift.gui.impl.lobby.awards.packers — IMPORTS → logging (Runtime module namespace reference)
- one_time_gift.gui.impl.lobby.awards.packers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:51Z | runtime_introspection | Read-only REPL inventory: 388 symbols and 363 relationships.
