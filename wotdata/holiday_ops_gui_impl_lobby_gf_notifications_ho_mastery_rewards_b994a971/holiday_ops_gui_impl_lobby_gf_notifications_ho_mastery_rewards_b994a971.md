# holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards runtime API

- Module: holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:01Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "AwardNotificationBase", 
    "HOMasteryRewards", 
    "ReceivingRewardsModel", 
    "absolute_import", 
    "backportTooltipDecorator", 
    "fromRawBonusesToBonuses", 
    "getMasteryProgressionBonusPacker", 
    "packBonusModelAndTooltipData"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.AwardNotificationBase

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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.AwardNotificationBase._fillRewardsList

- Kind: method
- Signature: (self, rewardsList, bonuses, sortMethod, packer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.AwardNotificationBase"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.AwardNotificationBase._onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.AwardNotificationBase"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_HOMasteryRewards__setRewards", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "_update", 
    "createToolTip", 
    "viewModel"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.AwardNotificationBase"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards._HOMasteryRewards__setRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_initialize", 
    "getButtonAction", 
    "getHugeRewardsType", 
    "getIsButtonDisabled", 
    "getLevel", 
    "getRewardsType", 
    "hugeRewards", 
    "onClick", 
    "rewards", 
    "setButtonAction", 
    "setIsButtonDisabled", 
    "setLevel"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel.getButtonAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel.getHugeRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel.getIsButtonDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel.getLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel.getRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel.hugeRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel.rewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel.setButtonAction

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel.setIsButtonDisabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel.setLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.backportTooltipDecorator

- Kind: function
- Signature: (tooltipItemsName=_tooltips, dataExtractor=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.fromRawBonusesToBonuses

- Kind: function
- Signature: (rawBonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.getMasteryProgressionBonusPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.packBonusModelAndTooltipData

- Kind: function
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

- holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.AwardNotificationBase — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.AwardNotificationBase._fillRewardsList (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.AwardNotificationBase — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.AwardNotificationBase._onClick (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.AwardNotificationBase — INHERITS → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards._HOMasteryRewards__setRewards (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards._update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards.createToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards — INHERITS → holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.AwardNotificationBase (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel.getButtonAction (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel.getHugeRewardsType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel.getIsButtonDisabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel.getRewardsType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel.setButtonAction (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel.setIsButtonDisabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel.setLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel.hugeRewards (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel.rewards (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel — INHERITS → gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:01Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 22 relationships.
