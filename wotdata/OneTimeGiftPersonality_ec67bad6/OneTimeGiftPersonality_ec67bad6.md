# OneTimeGiftPersonality runtime API

- Module: OneTimeGiftPersonality
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:09:47Z
- Symbols: 51
- Resources: 0

## Runtime symbols

### OneTimeGiftPersonality

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "LOG_DEBUG", 
    "ONE_TIME_GIFT_TOOLTIP_SET", 
    "OTGSeniorityRewardAwardView", 
    "OTGSeniorityRewardVehiclesView", 
    "OneTimeGiftAdditionalRewardsReceiveFormatter", 
    "OneTimeGiftCollectorRewardsReceiveFormatter", 
    "OneTimeGiftVehiclesReceiveFormatter", 
    "OneTimeGiftWDRCompensationReceiveFormatter", 
    "absolute_import", 
    "fini", 
    "gui_constants", 
    "init", 
    "preInit", 
    "registerLobbyTooltipsBuilders", 
    "registerMessengerClientFormatter", 
    "registerMessengerClientFormatters", 
    "registerOTGNotificationsListeners", 
    "registerOneTimeGiftController", 
    "registerScaleformLobbyPackages", 
    "registerSeniorityAwardViewClass", 
    "registerSeniorityAwardsExtraRewards", 
    "registerSeniorityVehicleViewClass", 
    "registerWDRSeniorityAwardsEventBanner", 
    "start", 
    "tryEnterOneTimeGift"
  ]
}

### OneTimeGiftPersonality.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### OneTimeGiftPersonality.OTGSeniorityRewardAwardView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_OTGSeniorityRewardAwardView__otgCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_getExtraBonuses", 
    "_getIsOtgRewardsAvailable", 
    "_needBlockShopTransition", 
    "_onLoading", 
    "_onSettingsChange"
  ], 
  "bases": [
    "one_time_gift.gui.shared.lock_overlays.NotificationsLockedView", 
    "gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView"
  ]
}

### OneTimeGiftPersonality.OTGSeniorityRewardAwardView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OneTimeGiftPersonality.OTGSeniorityRewardAwardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/seniority_reward_award_view.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OneTimeGiftPersonality.OTGSeniorityRewardAwardView._getExtraBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OneTimeGiftPersonality.OTGSeniorityRewardAwardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/seniority_reward_award_view.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OneTimeGiftPersonality.OTGSeniorityRewardAwardView._getIsOtgRewardsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OneTimeGiftPersonality.OTGSeniorityRewardAwardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/seniority_reward_award_view.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OneTimeGiftPersonality.OTGSeniorityRewardAwardView._needBlockShopTransition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "OneTimeGiftPersonality.OTGSeniorityRewardAwardView"
}

### OneTimeGiftPersonality.OTGSeniorityRewardAwardView._onLoading

- Kind: method
- Signature: (self, data, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OneTimeGiftPersonality.OTGSeniorityRewardAwardView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/seniority_reward_award_view.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### OneTimeGiftPersonality.OTGSeniorityRewardAwardView._onSettingsChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OneTimeGiftPersonality.OTGSeniorityRewardAwardView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/seniority_reward_award_view.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OneTimeGiftPersonality.OTGSeniorityRewardVehiclesView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_OTGSeniorityRewardVehiclesView__otgCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_getIsOtgRewardsAvailable", 
    "_onSettingsChange"
  ], 
  "bases": [
    "one_time_gift.gui.shared.lock_overlays.NotificationsLockedView", 
    "gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView"
  ]
}

### OneTimeGiftPersonality.OTGSeniorityRewardVehiclesView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OneTimeGiftPersonality.OTGSeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/seniority_awards_vehicles_view.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OneTimeGiftPersonality.OTGSeniorityRewardVehiclesView._getIsOtgRewardsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OneTimeGiftPersonality.OTGSeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/seniority_awards_vehicles_view.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OneTimeGiftPersonality.OTGSeniorityRewardVehiclesView._onSettingsChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OneTimeGiftPersonality.OTGSeniorityRewardVehiclesView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/seniority_awards_vehicles_view.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__BREAK_LINE", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__BULLET", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__CURRENCY_ORDER", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__INDENT", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__OTG_MESSAGES", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatAchievements", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatBulletList", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatCrewBook", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatCurrencies", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatCurrencyCount", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatCustomization", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatGoodies", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatItems", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatLines", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatPremium", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatSlots", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatTokens", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__formatVehicles", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__goodiesCache", 
    "_OneTimeGiftAdditionalRewardsReceiveFormatter__itemsCache", 
    "_TEMPLATE", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

### OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatAchievements

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/messenger/formatters/service_channel.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatBulletList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "lines", 
      "style"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "one_time_gift/scripts/client/one_time_gift/messenger/formatters/service_channel.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatCrewBook

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/messenger/formatters/service_channel.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatCurrencies

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/messenger/formatters/service_channel.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatCurrencyCount

- Kind: method
- Signature: (currencyName, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "currencyName", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/messenger/formatters/service_channel.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatCustomization

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/messenger/formatters/service_channel.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatGoodies

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/messenger/formatters/service_channel.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatItems

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/messenger/formatters/service_channel.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatLines

- Kind: method
- Signature: (self, lines)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lines"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/messenger/formatters/service_channel.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatPremium

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/messenger/formatters/service_channel.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatSlots

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "data", 
      "style"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "one_time_gift/scripts/client/one_time_gift/messenger/formatters/service_channel.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatTokens

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/messenger/formatters/service_channel.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatVehicles

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/messenger/formatters/service_channel.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter.format

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/messenger/formatters/service_channel.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### OneTimeGiftPersonality.OneTimeGiftCollectorRewardsReceiveFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_OneTimeGiftCollectorRewardsReceiveFormatter__BREAK_LINE", 
    "_OneTimeGiftCollectorRewardsReceiveFormatter__INDENT", 
    "_OneTimeGiftCollectorRewardsReceiveFormatter__OTG_MESSAGES", 
    "_OneTimeGiftCollectorRewardsReceiveFormatter__TEMPLATE", 
    "_OneTimeGiftCollectorRewardsReceiveFormatter__formatAchievements", 
    "_OneTimeGiftCollectorRewardsReceiveFormatter__formatLines", 
    "_OneTimeGiftCollectorRewardsReceiveFormatter__goodiesCache", 
    "_OneTimeGiftCollectorRewardsReceiveFormatter__itemsCache", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

### OneTimeGiftPersonality.OneTimeGiftCollectorRewardsReceiveFormatter._OneTimeGiftCollectorRewardsReceiveFormatter__formatAchievements

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OneTimeGiftPersonality.OneTimeGiftCollectorRewardsReceiveFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/messenger/formatters/service_channel.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OneTimeGiftPersonality.OneTimeGiftCollectorRewardsReceiveFormatter._OneTimeGiftCollectorRewardsReceiveFormatter__formatLines

- Kind: method
- Signature: (self, lines)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OneTimeGiftPersonality.OneTimeGiftCollectorRewardsReceiveFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lines"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/messenger/formatters/service_channel.py", 
    "first_line": 339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OneTimeGiftPersonality.OneTimeGiftCollectorRewardsReceiveFormatter.format

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OneTimeGiftPersonality.OneTimeGiftCollectorRewardsReceiveFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/messenger/formatters/service_channel.py", 
    "first_line": 299, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### OneTimeGiftPersonality.OneTimeGiftVehiclesReceiveFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_OneTimeGiftVehiclesReceiveFormatter__BREAK_LINE", 
    "_OneTimeGiftVehiclesReceiveFormatter__BULLET", 
    "_OneTimeGiftVehiclesReceiveFormatter__INDENT", 
    "_OneTimeGiftVehiclesReceiveFormatter__SEPARATOR", 
    "_OneTimeGiftVehiclesReceiveFormatter__TEMPLATE", 
    "_OneTimeGiftVehiclesReceiveFormatter__formatVehicles", 
    "_OneTimeGiftVehiclesReceiveFormatter__itemsCache", 
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

### OneTimeGiftPersonality.OneTimeGiftVehiclesReceiveFormatter._OneTimeGiftVehiclesReceiveFormatter__formatVehicles

- Kind: method
- Signature: (self, vehiclesData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OneTimeGiftPersonality.OneTimeGiftVehiclesReceiveFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehiclesData"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/messenger/formatters/service_channel.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OneTimeGiftPersonality.OneTimeGiftVehiclesReceiveFormatter.format

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "OneTimeGiftPersonality.OneTimeGiftVehiclesReceiveFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "one_time_gift/scripts/client/one_time_gift/messenger/formatters/service_channel.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### OneTimeGiftPersonality.OneTimeGiftWDRCompensationReceiveFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_TEMPLATE"
  ], 
  "bases": [
    "one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter"
  ]
}

### OneTimeGiftPersonality.fini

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
    "filename": "one_time_gift/scripts/client/OneTimeGiftPersonality.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OneTimeGiftPersonality.init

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
    "filename": "one_time_gift/scripts/client/OneTimeGiftPersonality.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OneTimeGiftPersonality.preInit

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
    "filename": "one_time_gift/scripts/client/OneTimeGiftPersonality.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OneTimeGiftPersonality.registerLobbyTooltipsBuilders

- Kind: function
- Signature: (builders)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "builders"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OneTimeGiftPersonality.registerMessengerClientFormatter

- Kind: function
- Signature: (msgType, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "msgType", 
      "formatter"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OneTimeGiftPersonality.registerMessengerClientFormatters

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
    "filename": "one_time_gift/scripts/client/OneTimeGiftPersonality.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OneTimeGiftPersonality.registerOTGNotificationsListeners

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
    "filename": "one_time_gift/scripts/client/one_time_gift/notification/__init__.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OneTimeGiftPersonality.registerOneTimeGiftController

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
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/game_control/__init__.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OneTimeGiftPersonality.registerScaleformLobbyPackages

- Kind: function
- Signature: (packages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "packages"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OneTimeGiftPersonality.registerSeniorityAwardViewClass

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 1489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OneTimeGiftPersonality.registerSeniorityAwardsExtraRewards

- Kind: function
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 1475, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### OneTimeGiftPersonality.registerSeniorityVehicleViewClass

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 1503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OneTimeGiftPersonality.registerWDRSeniorityAwardsEventBanner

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
    "filename": "one_time_gift/scripts/client/one_time_gift/gui/impl/lobby/wdr_seniority_awards_event_banner.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OneTimeGiftPersonality.start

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
    "filename": "one_time_gift/scripts/client/OneTimeGiftPersonality.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### OneTimeGiftPersonality.tryEnterOneTimeGift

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- OneTimeGiftPersonality.OTGSeniorityRewardAwardView — DECLARES_METHOD → OneTimeGiftPersonality.OTGSeniorityRewardAwardView._getEvents (Runtime class dictionary)
- OneTimeGiftPersonality.OTGSeniorityRewardAwardView — DECLARES_METHOD → OneTimeGiftPersonality.OTGSeniorityRewardAwardView._getExtraBonuses (Runtime class dictionary)
- OneTimeGiftPersonality.OTGSeniorityRewardAwardView — DECLARES_METHOD → OneTimeGiftPersonality.OTGSeniorityRewardAwardView._getIsOtgRewardsAvailable (Runtime class dictionary)
- OneTimeGiftPersonality.OTGSeniorityRewardAwardView — DECLARES_METHOD → OneTimeGiftPersonality.OTGSeniorityRewardAwardView._onLoading (Runtime class dictionary)
- OneTimeGiftPersonality.OTGSeniorityRewardAwardView — DECLARES_METHOD → OneTimeGiftPersonality.OTGSeniorityRewardAwardView._onSettingsChange (Runtime class dictionary)
- OneTimeGiftPersonality.OTGSeniorityRewardAwardView — DECLARES_PROPERTY → OneTimeGiftPersonality.OTGSeniorityRewardAwardView._needBlockShopTransition (Runtime property descriptor)
- OneTimeGiftPersonality.OTGSeniorityRewardAwardView — INHERITS → gui.impl.lobby.seniority_awards.seniority_reward_award_view.SeniorityRewardAwardView (Runtime class __bases__)
- OneTimeGiftPersonality.OTGSeniorityRewardAwardView — INHERITS → one_time_gift.gui.shared.lock_overlays.NotificationsLockedView (Runtime class __bases__)
- OneTimeGiftPersonality.OTGSeniorityRewardVehiclesView — DECLARES_METHOD → OneTimeGiftPersonality.OTGSeniorityRewardVehiclesView._getEvents (Runtime class dictionary)
- OneTimeGiftPersonality.OTGSeniorityRewardVehiclesView — DECLARES_METHOD → OneTimeGiftPersonality.OTGSeniorityRewardVehiclesView._getIsOtgRewardsAvailable (Runtime class dictionary)
- OneTimeGiftPersonality.OTGSeniorityRewardVehiclesView — DECLARES_METHOD → OneTimeGiftPersonality.OTGSeniorityRewardVehiclesView._onSettingsChange (Runtime class dictionary)
- OneTimeGiftPersonality.OTGSeniorityRewardVehiclesView — INHERITS → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view.SeniorityRewardVehiclesView (Runtime class __bases__)
- OneTimeGiftPersonality.OTGSeniorityRewardVehiclesView — INHERITS → one_time_gift.gui.shared.lock_overlays.NotificationsLockedView (Runtime class __bases__)
- OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter — DECLARES_METHOD → OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatAchievements (Runtime class dictionary)
- OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter — DECLARES_METHOD → OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatBulletList (Runtime class dictionary)
- OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter — DECLARES_METHOD → OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatCrewBook (Runtime class dictionary)
- OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter — DECLARES_METHOD → OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatCurrencies (Runtime class dictionary)
- OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter — DECLARES_METHOD → OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatCurrencyCount (Runtime class dictionary)
- OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter — DECLARES_METHOD → OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatCustomization (Runtime class dictionary)
- OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter — DECLARES_METHOD → OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatGoodies (Runtime class dictionary)
- OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter — DECLARES_METHOD → OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatItems (Runtime class dictionary)
- OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter — DECLARES_METHOD → OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatLines (Runtime class dictionary)
- OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter — DECLARES_METHOD → OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatPremium (Runtime class dictionary)
- OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter — DECLARES_METHOD → OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatSlots (Runtime class dictionary)
- OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter — DECLARES_METHOD → OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatTokens (Runtime class dictionary)
- OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter — DECLARES_METHOD → OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter._OneTimeGiftAdditionalRewardsReceiveFormatter__formatVehicles (Runtime class dictionary)
- OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter — DECLARES_METHOD → OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter.format (Runtime class dictionary)
- OneTimeGiftPersonality.OneTimeGiftAdditionalRewardsReceiveFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- OneTimeGiftPersonality.OneTimeGiftCollectorRewardsReceiveFormatter — DECLARES_METHOD → OneTimeGiftPersonality.OneTimeGiftCollectorRewardsReceiveFormatter._OneTimeGiftCollectorRewardsReceiveFormatter__formatAchievements (Runtime class dictionary)
- OneTimeGiftPersonality.OneTimeGiftCollectorRewardsReceiveFormatter — DECLARES_METHOD → OneTimeGiftPersonality.OneTimeGiftCollectorRewardsReceiveFormatter._OneTimeGiftCollectorRewardsReceiveFormatter__formatLines (Runtime class dictionary)
- OneTimeGiftPersonality.OneTimeGiftCollectorRewardsReceiveFormatter — DECLARES_METHOD → OneTimeGiftPersonality.OneTimeGiftCollectorRewardsReceiveFormatter.format (Runtime class dictionary)
- OneTimeGiftPersonality.OneTimeGiftCollectorRewardsReceiveFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- OneTimeGiftPersonality.OneTimeGiftVehiclesReceiveFormatter — DECLARES_METHOD → OneTimeGiftPersonality.OneTimeGiftVehiclesReceiveFormatter._OneTimeGiftVehiclesReceiveFormatter__formatVehicles (Runtime class dictionary)
- OneTimeGiftPersonality.OneTimeGiftVehiclesReceiveFormatter — DECLARES_METHOD → OneTimeGiftPersonality.OneTimeGiftVehiclesReceiveFormatter.format (Runtime class dictionary)
- OneTimeGiftPersonality.OneTimeGiftVehiclesReceiveFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- OneTimeGiftPersonality.OneTimeGiftWDRCompensationReceiveFormatter — INHERITS → one_time_gift.messenger.formatters.service_channel.OneTimeGiftAdditionalRewardsReceiveFormatter (Runtime class __bases__)
- OneTimeGiftPersonality — IMPORTS → one_time_gift.gui.gui_constants (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:09:47Z | runtime_introspection | Read-only REPL inventory: 51 symbols and 37 relationships.
