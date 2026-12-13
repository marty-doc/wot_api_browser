# fun_random.gui.impl.lobby.common.lootboxes runtime API

- Module: fun_random.gui.impl.lobby.common.lootboxes
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:03Z
- Symbols: 162
- Resources: 0

## Runtime symbols

### fun_random.gui.impl.lobby.common.lootboxes

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "AWARDS_SIZES", 
    "CreditsBonus", 
    "CrystalBonus", 
    "Currency", 
    "FEP_CATEGORY", 
    "FunAssetPacksMixin", 
    "FunRandomLootBoxTokenBonusPacker", 
    "FunRandomLootBoxTypes", 
    "FunRandomLootBoxVehiclesBonusUIPacker", 
    "FunRandomLootbox", 
    "FunRandomRewardLootBoxTokenBonusPacker", 
    "GoldBonus", 
    "IItemsCache", 
    "LOOTBOX_TOKEN_PREFIX", 
    "Money", 
    "MultiAwardVehiclesBonusUIPacker", 
    "R", 
    "TokenBonusModel", 
    "TokenBonusUIPacker", 
    "TooltipData", 
    "absolute_import", 
    "backport", 
    "decimal_round", 
    "dependency", 
    "getNonQuestBonuses", 
    "iteritems", 
    "packLootboxRewards", 
    "packLootboxes", 
    "parseBonusesWithProbabilities", 
    "sortTokenFunc", 
    "typing", 
    "viewvalues"
  ]
}

### fun_random.gui.impl.lobby.common.lootboxes.AWARDS_SIZES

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

### fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "getIcon", 
    "getIconLabel", 
    "getList", 
    "getTooltipIcon", 
    "hasIconFormat", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.IntegralBonus"
  ]
}

### fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus"
}

### fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus.getIconLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus"
}

### fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus.getList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus"
}

### fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus.getTooltipIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus"
}

### fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus.hasIconFormat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus"
}

### fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus"
}

### fun_random.gui.impl.lobby.common.lootboxes.CrystalBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getIcon", 
    "getIconLabel", 
    "getList", 
    "getWrappedEpicBonusList", 
    "hasIconFormat"
  ], 
  "bases": [
    "gui.server_events.bonuses.IntegralBonus"
  ]
}

### fun_random.gui.impl.lobby.common.lootboxes.CrystalBonus.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.CrystalBonus"
}

### fun_random.gui.impl.lobby.common.lootboxes.CrystalBonus.getIconLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.CrystalBonus"
}

### fun_random.gui.impl.lobby.common.lootboxes.CrystalBonus.getList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.CrystalBonus"
}

### fun_random.gui.impl.lobby.common.lootboxes.CrystalBonus.getWrappedEpicBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.CrystalBonus"
}

### fun_random.gui.impl.lobby.common.lootboxes.CrystalBonus.hasIconFormat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.CrystalBonus"
}

### fun_random.gui.impl.lobby.common.lootboxes.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### fun_random.gui.impl.lobby.common.lootboxes.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Currency"
}

### fun_random.gui.impl.lobby.common.lootboxes.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Currency"
}

### fun_random.gui.impl.lobby.common.lootboxes.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Currency"
}

### fun_random.gui.impl.lobby.common.lootboxes.FEP_CATEGORY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getModeAssetsConfiguration", 
    "getModeAssetsPointer", 
    "getModeDetailedUserName", 
    "getModeIconsResRoot", 
    "getModeLocalsResRoot", 
    "getModeNameKwargs", 
    "getModeUserName", 
    "getPrebattleConditionIcon"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin.getModeAssetsConfiguration

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin"
}

### fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin.getModeAssetsPointer

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin"
}

### fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin.getModeDetailedUserName

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin"
}

### fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin.getModeIconsResRoot

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin"
}

### fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin.getModeLocalsResRoot

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin"
}

### fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin.getModeNameKwargs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin"
}

### fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin.getModeUserName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin"
}

### fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin.getPrebattleConditionIcon

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin"
}

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_FunRandomLootBoxTokenBonusPacker__isBoxAvailable", 
    "_FunRandomLootBoxTokenBonusPacker__isSuitable", 
    "_FunRandomLootBoxTokenBonusPacker__packLootBox", 
    "_getContentId", 
    "_getIconPath", 
    "_getToolTip", 
    "_pack", 
    "itemsCache"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.TokenBonusUIPacker", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin"
  ]
}

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker._FunRandomLootBoxTokenBonusPacker__isBoxAvailable

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker"
}

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker._FunRandomLootBoxTokenBonusPacker__isSuitable

- Kind: method
- Signature: (cls, tokenID, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker"
}

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker._FunRandomLootBoxTokenBonusPacker__packLootBox

- Kind: method
- Signature: (cls, tokenID, model, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker"
}

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker"
}

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker._getIconPath

- Kind: method
- Signature: (cls, iconSize, rarity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker"
}

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker"
}

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker"
}

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "EPIC", 
    "LEGENDARY", 
    "ORDERED", 
    "ORDINARY", 
    "RARE", 
    "UNUSUAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxVehiclesBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "COMPENSATION_BONUSES_MAP", 
    "_getCompensation", 
    "_getVehicleCompensationTooltipContent"
  ], 
  "bases": [
    "gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker"
  ]
}

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxVehiclesBonusUIPacker._getCompensation

- Kind: method
- Signature: (cls, vehicle, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxVehiclesBonusUIPacker"
}

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxVehiclesBonusUIPacker._getVehicleCompensationTooltipContent

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxVehiclesBonusUIPacker"
}

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_initialize", 
    "getIconKey", 
    "getLabel", 
    "getRewards", 
    "getRewardsType", 
    "getShowRewardsNames", 
    "setIconKey", 
    "setLabel", 
    "setRewards", 
    "setShowRewardsNames"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox"
}

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox.getIconKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox"
}

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox.getLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox"
}

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox.getRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox"
}

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox.getRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox"
}

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox.getShowRewardsNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox"
}

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox.setIconKey

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox"
}

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox.setLabel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox"
}

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox.setRewards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox"
}

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox.setShowRewardsNames

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox"
}

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomRewardLootBoxTokenBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getIconPath"
  ], 
  "bases": [
    "fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker"
  ]
}

### fun_random.gui.impl.lobby.common.lootboxes.FunRandomRewardLootBoxTokenBonusPacker._getIconPath

- Kind: method
- Signature: (cls, iconSize, rarity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.FunRandomRewardLootBoxTokenBonusPacker"
}

### fun_random.gui.impl.lobby.common.lootboxes.GoldBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getIcon", 
    "getIconLabel", 
    "getList", 
    "hasIconFormat"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### fun_random.gui.impl.lobby.common.lootboxes.GoldBonus.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.GoldBonus"
}

### fun_random.gui.impl.lobby.common.lootboxes.GoldBonus.getIconLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.GoldBonus"
}

### fun_random.gui.impl.lobby.common.lootboxes.GoldBonus.getList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.GoldBonus"
}

### fun_random.gui.impl.lobby.common.lootboxes.GoldBonus.hasIconFormat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.GoldBonus"
}

### fun_random.gui.impl.lobby.common.lootboxes.IItemsCache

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

### fun_random.gui.impl.lobby.common.lootboxes.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.IItemsCache"
}

### fun_random.gui.impl.lobby.common.lootboxes.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.IItemsCache"
}

### fun_random.gui.impl.lobby.common.lootboxes.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.IItemsCache"
}

### fun_random.gui.impl.lobby.common.lootboxes.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.IItemsCache"
}

### fun_random.gui.impl.lobby.common.lootboxes.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.IItemsCache"
}

### fun_random.gui.impl.lobby.common.lootboxes.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.IItemsCache"
}

### fun_random.gui.impl.lobby.common.lootboxes.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.IItemsCache"
}

### fun_random.gui.impl.lobby.common.lootboxes.LOOTBOX_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### fun_random.gui.impl.lobby.common.lootboxes.Money

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 74, 
  "attribute_names": [
    "ALL", 
    "UNDEFINED", 
    "WEIGHT", 
    "_Money__convert", 
    "_Money__getCurrenciesIterator", 
    "_copy", 
    "_setValue", 
    "_values", 
    "apply", 
    "bpcoin", 
    "copy", 
    "credits", 
    "crystal", 
    "currencies", 
    "equipCoin", 
    "eventCoin", 
    "exchange", 
    "exchange_rates_with_discount_provider", 
    "extractMoneyDict", 
    "get", 
    "getCurrency", 
    "getNegative", 
    "getPositive", 
    "getSetCurrencies", 
    "getShortage", 
    "getSignValue", 
    "gold", 
    "hasMoney", 
    "isCompound", 
    "isCurrencyDefined", 
    "isDefined", 
    "isSet", 
    "items", 
    "iterallitems", 
    "iteritems", 
    "makeFrom", 
    "makeFromMoneyTuple", 
    "makeMoney", 
    "replace", 
    "replaceAll", 
    "toAbs", 
    "toDict", 
    "toDictsList", 
    "toMoneyTuple", 
    "toNonNegative", 
    "toSignDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.impl.lobby.common.lootboxes.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

### fun_random.gui.impl.lobby.common.lootboxes.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

### fun_random.gui.impl.lobby.common.lootboxes.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

### fun_random.gui.impl.lobby.common.lootboxes.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

### fun_random.gui.impl.lobby.common.lootboxes.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

### fun_random.gui.impl.lobby.common.lootboxes.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

### fun_random.gui.impl.lobby.common.lootboxes.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

### fun_random.gui.impl.lobby.common.lootboxes.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

### fun_random.gui.impl.lobby.common.lootboxes.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

### fun_random.gui.impl.lobby.common.lootboxes.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

### fun_random.gui.impl.lobby.common.lootboxes.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

### fun_random.gui.impl.lobby.common.lootboxes.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

### fun_random.gui.impl.lobby.common.lootboxes.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

### fun_random.gui.impl.lobby.common.lootboxes.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

### fun_random.gui.impl.lobby.common.lootboxes.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

### fun_random.gui.impl.lobby.common.lootboxes.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

### fun_random.gui.impl.lobby.common.lootboxes.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

### fun_random.gui.impl.lobby.common.lootboxes.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

### fun_random.gui.impl.lobby.common.lootboxes.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

### fun_random.gui.impl.lobby.common.lootboxes.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

### fun_random.gui.impl.lobby.common.lootboxes.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

### fun_random.gui.impl.lobby.common.lootboxes.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

### fun_random.gui.impl.lobby.common.lootboxes.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

### fun_random.gui.impl.lobby.common.lootboxes.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

### fun_random.gui.impl.lobby.common.lootboxes.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

### fun_random.gui.impl.lobby.common.lootboxes.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

### fun_random.gui.impl.lobby.common.lootboxes.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

### fun_random.gui.impl.lobby.common.lootboxes.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

### fun_random.gui.impl.lobby.common.lootboxes.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

### fun_random.gui.impl.lobby.common.lootboxes.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

### fun_random.gui.impl.lobby.common.lootboxes.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

### fun_random.gui.impl.lobby.common.lootboxes.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

### fun_random.gui.impl.lobby.common.lootboxes.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

### fun_random.gui.impl.lobby.common.lootboxes.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

### fun_random.gui.impl.lobby.common.lootboxes.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

### fun_random.gui.impl.lobby.common.lootboxes.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

### fun_random.gui.impl.lobby.common.lootboxes.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

### fun_random.gui.impl.lobby.common.lootboxes.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

### fun_random.gui.impl.lobby.common.lootboxes.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

### fun_random.gui.impl.lobby.common.lootboxes.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

### fun_random.gui.impl.lobby.common.lootboxes.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.Money"
}

### fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_MultiAwardVehiclesBonusUIPacker__convertCompensationTooltip", 
    "_SPECIAL_ALIAS", 
    "_getContentId", 
    "_getVehicleCompensationTooltipContent", 
    "_packCompensationTooltip", 
    "_packTooltip", 
    "_packVehicleBonusModel"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.VehiclesBonusUIPacker"
  ]
}

### fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker._MultiAwardVehiclesBonusUIPacker__convertCompensationTooltip

- Kind: method
- Signature: (cls, bonusComp, vehicle, tooltipData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker"
}

### fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker"
}

### fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker._getVehicleCompensationTooltipContent

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker"
}

### fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker._packCompensationTooltip

- Kind: method
- Signature: (cls, bonusComp, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker"
}

### fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker._packTooltip

- Kind: method
- Signature: (cls, bonus, vehicle, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker"
}

### fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker._packVehicleBonusModel

- Kind: method
- Signature: (cls, bonus, vInfo, isRent, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker"
}

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel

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

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel"
}

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel.getIconBig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel"
}

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel.getIconSmall

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel"
}

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel"
}

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel.setIconBig

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel"
}

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel.setIconSmall

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel"
}

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel.setUserName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel"
}

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker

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

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker"
}

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip

- Kind: method
- Signature: (cls, complexToken, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker"
}

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip

- Kind: method
- Signature: (cls, _, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker"
}

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip

- Kind: method
- Signature: (cls, complexToken, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker"
}

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip

- Kind: method
- Signature: (cls, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker"
}

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip

- Kind: method
- Signature: (cls, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker"
}

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker"
}

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken

- Kind: method
- Signature: (cls, model, bonus, complexToken, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker"
}

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken

- Kind: method
- Signature: (cls, model, bonus, _, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker"
}

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken

- Kind: method
- Signature: (cls, model, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker"
}

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken

- Kind: method
- Signature: (cls, model, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker"
}

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker"
}

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._getTokenBonusPackers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker"
}

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._getTokenBonusType

- Kind: method
- Signature: (cls, tokenID, complexToken)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker"
}

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker"
}

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._getTooltipsPackers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker"
}

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._isTokenForTooltipValid

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker"
}

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker"
}

### fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._packToken

- Kind: method
- Signature: (cls, bonusPacker, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker"
}

### fun_random.gui.impl.lobby.common.lootboxes.TooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TooltipData(tooltip, isSpecial, specialAlias, specialArgs, isWulfTooltip)

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isSpecial", 
    "isWulfTooltip", 
    "specialAlias", 
    "specialArgs", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### fun_random.gui.impl.lobby.common.lootboxes.TooltipData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TooltipData"
}

### fun_random.gui.impl.lobby.common.lootboxes.TooltipData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TooltipData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TooltipData"
}

### fun_random.gui.impl.lobby.common.lootboxes.TooltipData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TooltipData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TooltipData"
}

### fun_random.gui.impl.lobby.common.lootboxes.TooltipData.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TooltipData"
}

### fun_random.gui.impl.lobby.common.lootboxes.TooltipData.isWulfTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TooltipData"
}

### fun_random.gui.impl.lobby.common.lootboxes.TooltipData.specialAlias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TooltipData"
}

### fun_random.gui.impl.lobby.common.lootboxes.TooltipData.specialArgs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TooltipData"
}

### fun_random.gui.impl.lobby.common.lootboxes.TooltipData.tooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.common.lootboxes.TooltipData"
}

### fun_random.gui.impl.lobby.common.lootboxes.decimal_round

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.impl.lobby.common.lootboxes.getNonQuestBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.impl.lobby.common.lootboxes.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.impl.lobby.common.lootboxes.packLootboxRewards

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.impl.lobby.common.lootboxes.packLootboxes

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.impl.lobby.common.lootboxes.parseBonusesWithProbabilities

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.impl.lobby.common.lootboxes.sortTokenFunc

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.impl.lobby.common.lootboxes.viewvalues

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

- fun_random.gui.impl.lobby.common.lootboxes.AWARDS_SIZES — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus.getIcon (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus.getIconLabel (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus.getList (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus.getTooltipIcon (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus.hasIconFormat (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus.wrapToItemsPack (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.CreditsBonus — INHERITS → gui.server_events.bonuses.IntegralBonus (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.lootboxes.CrystalBonus — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.CrystalBonus.getIcon (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.CrystalBonus — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.CrystalBonus.getIconLabel (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.CrystalBonus — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.CrystalBonus.getList (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.CrystalBonus — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.CrystalBonus.getWrappedEpicBonusList (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.CrystalBonus — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.CrystalBonus.hasIconFormat (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.CrystalBonus — INHERITS → gui.server_events.bonuses.IntegralBonus (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.lootboxes.Currency — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.Currency.convertExternal (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Currency — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.Currency.currencyExternalName (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Currency — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.Currency.currencyInternalName (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin.getModeAssetsConfiguration (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin.getModeAssetsPointer (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin.getModeDetailedUserName (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin.getModeIconsResRoot (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin.getModeLocalsResRoot (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin.getModeNameKwargs (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin.getModeUserName (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin.getPrebattleConditionIcon (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunAssetPacksMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker._FunRandomLootBoxTokenBonusPacker__isBoxAvailable (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker._FunRandomLootBoxTokenBonusPacker__isSuitable (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker._FunRandomLootBoxTokenBonusPacker__packLootBox (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker._getContentId (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker._getIconPath (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker._getToolTip (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker._pack (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker — INHERITS → fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker — INHERITS → gui.shared.missions.packers.bonus.TokenBonusUIPacker (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxVehiclesBonusUIPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxVehiclesBonusUIPacker._getCompensation (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxVehiclesBonusUIPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxVehiclesBonusUIPacker._getVehicleCompensationTooltipContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxVehiclesBonusUIPacker — INHERITS → gui.impl.lobby.awards.packers.MultiAwardVehiclesBonusUIPacker (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox._initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox.getIconKey (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox.getLabel (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox.getRewards (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox.getRewardsType (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox.getShowRewardsNames (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox.setIconKey (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox.setLabel (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox.setRewards (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox.setShowRewardsNames (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootbox — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomRewardLootBoxTokenBonusPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.FunRandomRewardLootBoxTokenBonusPacker._getIconPath (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.FunRandomRewardLootBoxTokenBonusPacker — INHERITS → fun_random.gui.impl.lobby.common.lootboxes.FunRandomLootBoxTokenBonusPacker (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.lootboxes.GoldBonus — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.GoldBonus.getIcon (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.GoldBonus — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.GoldBonus.getIconLabel (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.GoldBonus — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.GoldBonus.getList (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.GoldBonus — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.GoldBonus.hasIconFormat (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.GoldBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.lootboxes.IItemsCache — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.IItemsCache.fini (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.IItemsCache — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.IItemsCache.init (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.IItemsCache — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.IItemsCache.onDisconnected (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.IItemsCache — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.IItemsCache.update (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.IItemsCache — DECLARES_PROPERTY → fun_random.gui.impl.lobby.common.lootboxes.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- fun_random.gui.impl.lobby.common.lootboxes.IItemsCache — DECLARES_PROPERTY → fun_random.gui.impl.lobby.common.lootboxes.IItemsCache.items (Runtime property descriptor)
- fun_random.gui.impl.lobby.common.lootboxes.IItemsCache — DECLARES_PROPERTY → fun_random.gui.impl.lobby.common.lootboxes.IItemsCache.waitForSync (Runtime property descriptor)
- fun_random.gui.impl.lobby.common.lootboxes.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.lootboxes.Money — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.Money._Money__convert (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.Money._copy (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.Money._setValue (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.Money.apply (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.Money.copy (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.Money.exchange (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.Money.extractMoneyDict (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.Money.get (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.Money.getCurrency (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.Money.getNegative (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.Money.getPositive (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.Money.getSetCurrencies (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.Money.getShortage (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.Money.getSignValue (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.Money.hasMoney (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.Money.isCompound (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.Money.isCurrencyDefined (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.Money.isDefined (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.Money.isSet (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.Money.items (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.Money.iterallitems (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.Money.iteritems (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.Money.makeFrom (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.Money.makeFromMoneyTuple (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.Money.makeMoney (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.Money.replace (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.Money.replaceAll (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.Money.toAbs (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.Money.toDict (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.Money.toDictsList (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.Money.toMoneyTuple (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.Money.toNonNegative (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.Money.toSignDict (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.Money — DECLARES_PROPERTY → fun_random.gui.impl.lobby.common.lootboxes.Money.bpcoin (Runtime property descriptor)
- fun_random.gui.impl.lobby.common.lootboxes.Money — DECLARES_PROPERTY → fun_random.gui.impl.lobby.common.lootboxes.Money.credits (Runtime property descriptor)
- fun_random.gui.impl.lobby.common.lootboxes.Money — DECLARES_PROPERTY → fun_random.gui.impl.lobby.common.lootboxes.Money.crystal (Runtime property descriptor)
- fun_random.gui.impl.lobby.common.lootboxes.Money — DECLARES_PROPERTY → fun_random.gui.impl.lobby.common.lootboxes.Money.currencies (Runtime property descriptor)
- fun_random.gui.impl.lobby.common.lootboxes.Money — DECLARES_PROPERTY → fun_random.gui.impl.lobby.common.lootboxes.Money.equipCoin (Runtime property descriptor)
- fun_random.gui.impl.lobby.common.lootboxes.Money — DECLARES_PROPERTY → fun_random.gui.impl.lobby.common.lootboxes.Money.eventCoin (Runtime property descriptor)
- fun_random.gui.impl.lobby.common.lootboxes.Money — DECLARES_PROPERTY → fun_random.gui.impl.lobby.common.lootboxes.Money.gold (Runtime property descriptor)
- fun_random.gui.impl.lobby.common.lootboxes.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker._MultiAwardVehiclesBonusUIPacker__convertCompensationTooltip (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker._getContentId (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker._getVehicleCompensationTooltipContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker._packCompensationTooltip (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker._packTooltip (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker._packVehicleBonusModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.MultiAwardVehiclesBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.VehiclesBonusUIPacker (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel._initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel.getIconBig (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel.getIconSmall (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel.getUserName (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel.setIconBig (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel.setIconSmall (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel.setUserName (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._getContentId (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._getTokenBonusPackers (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._getTokenBonusType (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._getToolTip (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._getTooltipsPackers (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._isTokenForTooltipValid (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._pack (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker._packToken (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TokenBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.lootboxes.TooltipData — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.TooltipData._asdict (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TooltipData — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.TooltipData._make (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TooltipData — DECLARES_METHOD → fun_random.gui.impl.lobby.common.lootboxes.TooltipData._replace (Runtime class dictionary)
- fun_random.gui.impl.lobby.common.lootboxes.TooltipData — DECLARES_PROPERTY → fun_random.gui.impl.lobby.common.lootboxes.TooltipData.isSpecial (Runtime property descriptor)
- fun_random.gui.impl.lobby.common.lootboxes.TooltipData — DECLARES_PROPERTY → fun_random.gui.impl.lobby.common.lootboxes.TooltipData.isWulfTooltip (Runtime property descriptor)
- fun_random.gui.impl.lobby.common.lootboxes.TooltipData — DECLARES_PROPERTY → fun_random.gui.impl.lobby.common.lootboxes.TooltipData.specialAlias (Runtime property descriptor)
- fun_random.gui.impl.lobby.common.lootboxes.TooltipData — DECLARES_PROPERTY → fun_random.gui.impl.lobby.common.lootboxes.TooltipData.specialArgs (Runtime property descriptor)
- fun_random.gui.impl.lobby.common.lootboxes.TooltipData — DECLARES_PROPERTY → fun_random.gui.impl.lobby.common.lootboxes.TooltipData.tooltip (Runtime property descriptor)
- fun_random.gui.impl.lobby.common.lootboxes.TooltipData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- fun_random.gui.impl.lobby.common.lootboxes — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- fun_random.gui.impl.lobby.common.lootboxes — IMPORTS → helpers.dependency (Runtime module namespace reference)
- fun_random.gui.impl.lobby.common.lootboxes — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:22Z | runtime_introspection | Read-only REPL inventory: 162 symbols and 155 relationships.
- 2026-12-13T12:18:03Z | runtime_introspection | Read-only REPL inventory: 162 symbols and 155 relationships.
