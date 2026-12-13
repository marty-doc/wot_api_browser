# gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view runtime API

- Module: gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:39Z
- Symbols: 109
- Resources: 0

## Runtime symbols

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "AdditionalRewardsTooltip", 
    "BASE_EVENT_NAME", 
    "BackportTooltipWindow", 
    "Currency", 
    "DecoratedTooltipWindow", 
    "IOffersDataProvider", 
    "MAIN_REWARD_PREFIX", 
    "MainRewardModel", 
    "OFFER_TOKEN_PREFIX", 
    "PSTokenBonusUIPacker", 
    "PlayerSubscriptionRewardWindowView", 
    "R", 
    "TmanTemplateBonusPacker", 
    "TokenBonusUIPacker", 
    "ViewImpl", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getDefaultBonusPackersMap", 
    "getMissionInfoData", 
    "getTutorialBonuses", 
    "logging", 
    "showOfferGiftsWindow", 
    "splitBonuses", 
    "typing"
  ]
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillBonusesArray", 
    "_getHeader", 
    "_getHeaderCount", 
    "_getHeaderWithCount", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip._fillBonusesArray

- Kind: method
- Signature: (bonusModels, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip._getHeader

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip._getHeaderCount

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip._getHeaderWithCount

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip._onLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.BASE_EVENT_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.BackportTooltipWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.Currency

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

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.Currency"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.Currency"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.Currency"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.DecoratedTooltipWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_onReady", 
    "_posX", 
    "_posY", 
    "move"
  ], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.DecoratedTooltipWindow._onReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.DecoratedTooltipWindow"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.DecoratedTooltipWindow.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.DecoratedTooltipWindow"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "fini", 
    "getAmountOfGiftsGenerated", 
    "getAvailableOffers", 
    "getAvailableOffersByToken", 
    "getCdnResourcePath", 
    "getOffer", 
    "getOfferByToken", 
    "getReceivedGifts", 
    "getUnlockedOffers", 
    "iAvailableOffers", 
    "iUnlockedOffers", 
    "init", 
    "isBannerSeen", 
    "isCdnResourcesReady", 
    "isOfferAvailable", 
    "isOfferUnlocked", 
    "isSynced", 
    "onOffersUpdated", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.getAmountOfGiftsGenerated

- Kind: method
- Signature: (self, tokenID, mainTokenCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.getAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.getAvailableOffersByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.getCdnResourcePath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.getOffer

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.getOfferByToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.getReceivedGifts

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.getUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.iAvailableOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.iUnlockedOffers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.isBannerSeen

- Kind: method
- Signature: (self, offerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.isCdnResourcesReady

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.isOfferAvailable

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.isOfferUnlocked

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.isSynced

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.MAIN_REWARD_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.MainRewardModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getDescription", 
    "getImage", 
    "setDescription", 
    "setImage"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.MainRewardModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.MainRewardModel"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.MainRewardModel.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.MainRewardModel"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.MainRewardModel.getImage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.MainRewardModel"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.MainRewardModel.setDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.MainRewardModel"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.MainRewardModel.setImage

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.MainRewardModel"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.OFFER_TOKEN_PREFIX

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PSTokenBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_PSTokenBonusUIPacker__packBattleBonusX5Token"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
  ]
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PSTokenBonusUIPacker._PSTokenBonusUIPacker__packBattleBonusX5Token

- Kind: method
- Signature: (cls, model, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PSTokenBonusUIPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_BONUSES_ORDER", 
    "_PlayerSubscriptionRewardWindowView__getOffer", 
    "_PlayerSubscriptionRewardWindowView__getPackerMap", 
    "_PlayerSubscriptionRewardWindowView__keySortOrder", 
    "_PlayerSubscriptionRewardWindowView__onChoseButtonClick", 
    "_PlayerSubscriptionRewardWindowView__onCloseButtonClick", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getBonuses", 
    "_getEvents", 
    "_initRewardsList", 
    "_initialize", 
    "_offersProvider", 
    "_setMainRewards", 
    "_setTitles", 
    "createToolTip", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView._PlayerSubscriptionRewardWindowView__getOffer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView._PlayerSubscriptionRewardWindowView__getPackerMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView._PlayerSubscriptionRewardWindowView__keySortOrder

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView._PlayerSubscriptionRewardWindowView__onChoseButtonClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView._PlayerSubscriptionRewardWindowView__onCloseButtonClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView._getBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView._initRewardsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView._setMainRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView._setTitles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TmanTemplateBonusPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_TmanTemplateBonusPacker__getBonusImageName", 
    "_getContentId", 
    "_getToolTip", 
    "_pack", 
    "_packTmanTemplateToken"
  ], 
  "bases": [
    "gui.battle_pass.battle_pass_bonuses_packers._BattlePassFinalBonusPacker"
  ]
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TmanTemplateBonusPacker._TmanTemplateBonusPacker__getBonusImageName

- Kind: method
- Signature: (cls, recruitInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TmanTemplateBonusPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TmanTemplateBonusPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TmanTemplateBonusPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TmanTemplateBonusPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TmanTemplateBonusPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TmanTemplateBonusPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TmanTemplateBonusPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TmanTemplateBonusPacker._packTmanTemplateToken

- Kind: method
- Signature: (cls, tokenID, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TmanTemplateBonusPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker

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

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip

- Kind: method
- Signature: (cls, complexToken, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip

- Kind: method
- Signature: (cls, _, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip

- Kind: method
- Signature: (cls, complexToken, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip

- Kind: method
- Signature: (cls, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip

- Kind: method
- Signature: (cls, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken

- Kind: method
- Signature: (cls, model, bonus, complexToken, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken

- Kind: method
- Signature: (cls, model, bonus, _, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken

- Kind: method
- Signature: (cls, model, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken

- Kind: method
- Signature: (cls, model, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._getTokenBonusPackers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._getTokenBonusType

- Kind: method
- Signature: (cls, tokenID, complexToken)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._getTooltipsPackers

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._isTokenForTooltipValid

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._packToken

- Kind: method
- Signature: (cls, bonusPacker, bonus, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl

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

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl"
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view._logger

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

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.getDefaultBonusPackersMap

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.getMissionInfoData

- Kind: function
- Signature: (event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.getTutorialBonuses

- Kind: function
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.showOfferGiftsWindow

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.splitBonuses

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

- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip._fillBonusesArray (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip._getHeader (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip._getHeaderCount (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip._getHeaderWithCount (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip — DECLARES_PROPERTY → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.AdditionalRewardsTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.BackportTooltipWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.Currency — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.Currency — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.Currency — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.DecoratedTooltipWindow — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.DecoratedTooltipWindow._onReady (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.DecoratedTooltipWindow — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.DecoratedTooltipWindow.move (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.DecoratedTooltipWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.fini (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.getAmountOfGiftsGenerated (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.getAvailableOffers (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.getAvailableOffersByToken (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.getCdnResourcePath (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.getOffer (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.getOfferByToken (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.getReceivedGifts (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.getUnlockedOffers (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.iAvailableOffers (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.iUnlockedOffers (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.init (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.isBannerSeen (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.isCdnResourcesReady (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.isOfferAvailable (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.isOfferUnlocked (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.start (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.stop (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.update (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider — DECLARES_PROPERTY → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider.isSynced (Runtime property descriptor)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.IOffersDataProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.MainRewardModel — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.MainRewardModel._initialize (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.MainRewardModel — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.MainRewardModel.getDescription (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.MainRewardModel — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.MainRewardModel.getImage (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.MainRewardModel — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.MainRewardModel.setDescription (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.MainRewardModel — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.MainRewardModel.setImage (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.MainRewardModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PSTokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PSTokenBonusUIPacker._PSTokenBonusUIPacker__packBattleBonusX5Token (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PSTokenBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.TokenBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView._PlayerSubscriptionRewardWindowView__getOffer (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView._PlayerSubscriptionRewardWindowView__getPackerMap (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView._PlayerSubscriptionRewardWindowView__keySortOrder (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView._PlayerSubscriptionRewardWindowView__onChoseButtonClick (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView._PlayerSubscriptionRewardWindowView__onCloseButtonClick (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView._getBonuses (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView._getEvents (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView._initRewardsList (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView._initialize (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView._setMainRewards (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView._setTitles (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView — DECLARES_PROPERTY → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView.viewModel (Runtime property descriptor)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.PlayerSubscriptionRewardWindowView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TmanTemplateBonusPacker — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TmanTemplateBonusPacker._TmanTemplateBonusPacker__getBonusImageName (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TmanTemplateBonusPacker — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TmanTemplateBonusPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TmanTemplateBonusPacker — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TmanTemplateBonusPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TmanTemplateBonusPacker — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TmanTemplateBonusPacker._pack (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TmanTemplateBonusPacker — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TmanTemplateBonusPacker._packTmanTemplateToken (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TmanTemplateBonusPacker — INHERITS → gui.battle_pass.battle_pass_bonuses_packers._BattlePassFinalBonusPacker (Runtime class __bases__)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._getTokenBonusPackers (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._getTokenBonusType (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._getTooltipsPackers (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._isTokenForTooltipValid (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker._packToken (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.TokenBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.player_subscriptions.player_subscriptions_reward_window_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T23:01:57Z | runtime_introspection | Read-only REPL inventory: 109 symbols and 106 relationships.
- 2026-12-13T12:24:39Z | runtime_introspection | Read-only REPL inventory: 109 symbols and 106 relationships.
