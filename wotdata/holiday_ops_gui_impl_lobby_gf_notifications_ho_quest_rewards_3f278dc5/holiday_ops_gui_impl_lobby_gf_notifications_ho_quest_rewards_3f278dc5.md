# holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards runtime API

- Module: holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:01Z
- Symbols: 50
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "AwardNotificationBase", 
    "DecorationTooltip", 
    "GuestsQuestsTokens", 
    "HOQuestReward", 
    "HoChallengeRewardsModel", 
    "ICelebrityController", 
    "NyEconomicBonusTooltip", 
    "NyGiftMachineTokenTooltip", 
    "R", 
    "Type", 
    "absolute_import", 
    "backportTooltipDecorator", 
    "dependency", 
    "flashObject2Dict", 
    "getHOCelebrityGuestRewardBonuses", 
    "guestQuestBonusSortOrder"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.AwardNotificationBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillRewardsList", 
    "_onClick"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.AwardNotificationBase._fillRewardsList

- Kind: method
- Signature: (self, rewardsList, bonuses, sortMethod, packer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.AwardNotificationBase"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.AwardNotificationBase._onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.AwardNotificationBase"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.DecorationTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_DecorationTooltip__hoController", 
    "_DecorationTooltip__itemsCache", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.DecorationTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.DecorationTooltip"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.DecorationTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.DecorationTooltip"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.GuestsQuestsTokens

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ACTION_TOKEN_PREFIX", 
    "ECONOMIC_GUESTS_TOKENS", 
    "GUESTS_ALL", 
    "GUEST_A", 
    "GUEST_ALL_COMPLETED", 
    "GUEST_A_COMPLETED", 
    "GUEST_DEPENDENCIES", 
    "GUEST_TOKEN", 
    "TOKEN_SACK_OWNER", 
    "generateDefaultActionToken", 
    "getGuestCompletedTokenName", 
    "getUIActionIconID", 
    "isActionToken"
  ], 
  "bases": [
    "holiday_ops_common.settings.GuestsQuestsConsts"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.GuestsQuestsTokens.generateDefaultActionToken

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.GuestsQuestsTokens"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.GuestsQuestsTokens.getGuestCompletedTokenName

- Kind: method
- Signature: (cls, guestName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.GuestsQuestsTokens"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.GuestsQuestsTokens.getUIActionIconID

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.GuestsQuestsTokens"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.GuestsQuestsTokens.isActionToken

- Kind: method
- Signature: (cls, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.GuestsQuestsTokens"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_HOQuestReward__celebrityController", 
    "_HOQuestReward__setRewards", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "_update", 
    "createToolTip", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.AwardNotificationBase"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward._HOQuestReward__setRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getCelebrity", 
    "getCompletedQuestsQuantity", 
    "getQuestsQuantity", 
    "getTotalQuestsQuantity", 
    "getType", 
    "setCelebrity", 
    "setCompletedQuestsQuantity", 
    "setQuestsQuantity", 
    "setTotalQuestsQuantity", 
    "setType"
  ], 
  "bases": [
    "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.notifications.receiving_rewards_model.ReceivingRewardsModel"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel.getCelebrity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel.getCompletedQuestsQuantity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel.getQuestsQuantity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel.getTotalQuestsQuantity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel.setCelebrity

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel.setCompletedQuestsQuantity

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel.setQuestsQuantity

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel.setTotalQuestsQuantity

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "doActionByCelebActionToken", 
    "getAllReceivedTokens", 
    "getAllTokens", 
    "getCompletedGuestQuestsCount", 
    "isGuestQuestCompleted", 
    "isGuestQuestsCompletedFully", 
    "onCelebActionTokenUpdated", 
    "onCelebCompletedTokensUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController.doActionByCelebActionToken

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController.getAllReceivedTokens

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController.getAllTokens

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController.getCompletedGuestQuestsCount

- Kind: method
- Signature: (self, guestName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController.isGuestQuestCompleted

- Kind: method
- Signature: (self, guestQuest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController.isGuestQuestsCompletedFully

- Kind: method
- Signature: (self, guestNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.NyEconomicBonusTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_NyEconomicBonusTooltip__updateEconomicBonus", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.NyEconomicBonusTooltip._NyEconomicBonusTooltip__updateEconomicBonus

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.NyEconomicBonusTooltip"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.NyEconomicBonusTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.NyEconomicBonusTooltip"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.NyEconomicBonusTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.NyEconomicBonusTooltip"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.NyGiftMachineTokenTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.NyGiftMachineTokenTooltip._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.NyGiftMachineTokenTooltip"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.NyGiftMachineTokenTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.NyGiftMachineTokenTooltip"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.Type

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CHALLENGE", 
    "QUEST", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.backportTooltipDecorator

- Kind: function
- Signature: (tooltipItemsName=_tooltips, dataExtractor=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.flashObject2Dict

- Kind: function
- Signature: (obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.getHOCelebrityGuestRewardBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.guestQuestBonusSortOrder

- Kind: function
- Signature: (bonusItems)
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

- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.AwardNotificationBase — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.AwardNotificationBase._fillRewardsList (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.AwardNotificationBase — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.AwardNotificationBase._onClick (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.AwardNotificationBase — INHERITS → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.DecorationTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.DecorationTooltip._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.DecorationTooltip — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.DecorationTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.DecorationTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.GuestsQuestsTokens — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.GuestsQuestsTokens.generateDefaultActionToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.GuestsQuestsTokens — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.GuestsQuestsTokens.getGuestCompletedTokenName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.GuestsQuestsTokens — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.GuestsQuestsTokens.getUIActionIconID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.GuestsQuestsTokens — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.GuestsQuestsTokens.isActionToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.GuestsQuestsTokens — INHERITS → holiday_ops_common.settings.GuestsQuestsConsts (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward._HOQuestReward__setRewards (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward._update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward.createToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward — INHERITS → holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.AwardNotificationBase (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel.getCelebrity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel.getCompletedQuestsQuantity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel.getQuestsQuantity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel.getTotalQuestsQuantity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel.getType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel.setCelebrity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel.setCompletedQuestsQuantity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel.setQuestsQuantity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel.setTotalQuestsQuantity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel.setType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel — INHERITS → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.notifications.receiving_rewards_model.ReceivingRewardsModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController.doActionByCelebActionToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController.getAllReceivedTokens (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController.getAllTokens (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController.getCompletedGuestQuestsCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController.isGuestQuestCompleted (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController.isGuestQuestsCompletedFully (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.NyEconomicBonusTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.NyEconomicBonusTooltip._NyEconomicBonusTooltip__updateEconomicBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.NyEconomicBonusTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.NyEconomicBonusTooltip._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.NyEconomicBonusTooltip — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.NyEconomicBonusTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.NyEconomicBonusTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.NyGiftMachineTokenTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.NyGiftMachineTokenTooltip._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.NyGiftMachineTokenTooltip — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.NyGiftMachineTokenTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.NyGiftMachineTokenTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.Type — INHERITS → enum.Enum (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:01Z | runtime_introspection | Read-only REPL inventory: 50 symbols and 46 relationships.
