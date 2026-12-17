# holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank runtime API

- Module: holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:54:54Z
- Symbols: 66
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "AwardNotificationBase", 
    "FriendsState", 
    "GUI_ITEM_TYPE", 
    "HOPiggyBankMultipleRewards", 
    "HOPiggyBankSingleReward", 
    "HoPiggyBankMultipleRewardsModel", 
    "HoPiggyBankSingleRewardModel", 
    "IFriendServiceController", 
    "IItemsCache", 
    "absolute_import", 
    "backportTooltipDecorator", 
    "bonusesSortOrder", 
    "dependency", 
    "fromRawBonusesToBonuses", 
    "getPiggyBankBonusPacker", 
    "splitHugeBonuses"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.AwardNotificationBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.AwardNotificationBase._fillRewardsList

- Kind: method
- Signature: (self, rewardsList, bonuses, sortMethod, packer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.AwardNotificationBase", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "rewardsList", 
      "bonuses", 
      "sortMethod", 
      "packer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/award_notification_base.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.AwardNotificationBase._onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.AwardNotificationBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/award_notification_base.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.FriendsState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getBackNavigationDescription"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.HolidayOpsStylePreviewMixin", 
    "holiday_ops.gui.impl.lobby.states.BaseState"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.FriendsState.getBackNavigationDescription

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.FriendsState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/states.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankMultipleRewards

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_update", 
    "viewModel"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankMultipleRewards._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankMultipleRewards", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/ho_piggy_bank.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankMultipleRewards.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankMultipleRewards"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_HOPiggyBankSingleReward__friendsService", 
    "_HOPiggyBankSingleReward__itemsCache", 
    "_HOPiggyBankSingleReward__onGoToFriends", 
    "_HOPiggyBankSingleReward__onStylePreview", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canNavigate", 
    "_getEvents", 
    "_hasBonusStyle", 
    "_onLoading", 
    "_update", 
    "createToolTip", 
    "viewModel"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.AwardNotificationBase"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward._HOPiggyBankSingleReward__onGoToFriends

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/ho_piggy_bank.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward._HOPiggyBankSingleReward__onStylePreview

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/ho_piggy_bank.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward._canNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/ho_piggy_bank.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/ho_piggy_bank.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward._hasBonusStyle

- Kind: method
- Signature: (bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/ho_piggy_bank.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/ho_piggy_bank.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/ho_piggy_bank.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/holiday_ops_helper.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankMultipleRewardsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "additionalRewards", 
    "getAdditionalRewardsType"
  ], 
  "bases": [
    "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.notifications.ho_piggy_bank_single_reward_model.HoPiggyBankSingleRewardModel"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankMultipleRewardsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankMultipleRewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/notifications/ho_piggy_bank_multiple_rewards_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankMultipleRewardsModel.additionalRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankMultipleRewardsModel"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankMultipleRewardsModel.getAdditionalRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankMultipleRewardsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/notifications/ho_piggy_bank_multiple_rewards_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getIsButtonDisabled", 
    "getIsStyle", 
    "getRewardsType", 
    "onGoToFriends", 
    "onStylePreview", 
    "rewards", 
    "setIsButtonDisabled", 
    "setIsStyle"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/notifications/ho_piggy_bank_single_reward_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel.getIsButtonDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/notifications/ho_piggy_bank_single_reward_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel.getIsStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/notifications/ho_piggy_bank_single_reward_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel.getRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/notifications/ho_piggy_bank_single_reward_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel.rewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel.setIsButtonDisabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/notifications/ho_piggy_bank_single_reward_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel.setIsStyle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/notifications/ho_piggy_bank_single_reward_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "addBestFriend", 
    "bestFriendList", 
    "collectFriendResources", 
    "deleteBestFriend", 
    "enterFriendHangar", 
    "friendHangarSpaId", 
    "friendList", 
    "getBestFriendsResourceData", 
    "getFriendCollectingCooldownTime", 
    "getFriendName", 
    "getFriendState", 
    "getFriendTokens", 
    "hasBeenUpdatedOnce", 
    "isFriendOnline", 
    "isInFriendHangar", 
    "isServiceEnabled", 
    "leaveFriendHangar", 
    "maxBestFriendsCount", 
    "onBestFriendsUpdated", 
    "onFriendHangarEnter", 
    "onFriendHangarExit", 
    "onFriendServiceStateChanged", 
    "onSwitchFriendCollectingState", 
    "preLeaveFriendHangar", 
    "updateFriendList"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.addBestFriend

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.bestFriendList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.collectFriendResources

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 528, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.deleteBestFriend

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.enterFriendHangar

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.friendHangarSpaId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.friendList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.getBestFriendsResourceData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.getFriendCollectingCooldownTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.getFriendName

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 531, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.getFriendState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 508, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.getFriendTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 517, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.hasBeenUpdatedOnce

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.isFriendOnline

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "spaId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 534, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.isInFriendHangar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.isServiceEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.leaveFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.maxBestFriendsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.preLeaveFriendHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/skeletons/game_control.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.updateFriendList

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache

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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache"
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.backportTooltipDecorator

- Kind: function
- Signature: (tooltipItemsName=_tooltips, dataExtractor=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "tooltipItemsName", 
      "dataExtractor"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "_tooltips", 
      ""
    ], 
    "filename": "holiday_ops/scripts/client/holiday_ops/helpers/holiday_ops_helper.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.bonusesSortOrder

- Kind: function
- Signature: (bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/award_notification_base.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.fromRawBonusesToBonuses

- Kind: function
- Signature: (rawBonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rawBonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/award_notification_base.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.getPiggyBankBonusPacker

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
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/helpers/ho_bonus_packer.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.splitHugeBonuses

- Kind: function
- Signature: (bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/award_notification_base.py", 
    "first_line": 64, 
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

- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.AwardNotificationBase — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.AwardNotificationBase._fillRewardsList (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.AwardNotificationBase — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.AwardNotificationBase._onClick (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.AwardNotificationBase — INHERITS → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.FriendsState — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.FriendsState.getBackNavigationDescription (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.FriendsState — INHERITS → holiday_ops.gui.impl.lobby.states.BaseState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.FriendsState — INHERITS → holiday_ops.gui.impl.lobby.states.HolidayOpsStylePreviewMixin (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankMultipleRewards — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankMultipleRewards._update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankMultipleRewards — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankMultipleRewards.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankMultipleRewards — INHERITS → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward._HOPiggyBankSingleReward__onGoToFriends (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward._HOPiggyBankSingleReward__onStylePreview (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward._canNavigate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward._hasBonusStyle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward._update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward.createToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward — INHERITS → holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.AwardNotificationBase (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankMultipleRewardsModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankMultipleRewardsModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankMultipleRewardsModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankMultipleRewardsModel.getAdditionalRewardsType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankMultipleRewardsModel — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankMultipleRewardsModel.additionalRewards (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankMultipleRewardsModel — INHERITS → holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.notifications.ho_piggy_bank_single_reward_model.HoPiggyBankSingleRewardModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel.getIsButtonDisabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel.getIsStyle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel.getRewardsType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel.setIsButtonDisabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel.setIsStyle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel.rewards (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel — INHERITS → gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.addBestFriend (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.collectFriendResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.deleteBestFriend (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.enterFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.getBestFriendsResourceData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.getFriendCollectingCooldownTime (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.getFriendName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.getFriendState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.getFriendTokens (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.isFriendOnline (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.leaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.preLeaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.updateFriendList (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.bestFriendList (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.friendHangarSpaId (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.friendList (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.hasBeenUpdatedOnce (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.isInFriendHangar (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.isServiceEnabled (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.maxBestFriendsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache.update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache.items (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:54:54Z | runtime_introspection | Read-only REPL inventory: 66 symbols and 62 relationships.
