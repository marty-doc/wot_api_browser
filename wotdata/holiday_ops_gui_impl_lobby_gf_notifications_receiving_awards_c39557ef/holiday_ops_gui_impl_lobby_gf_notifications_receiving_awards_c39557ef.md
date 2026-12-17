# holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards runtime API

- Module: holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:54:59Z
- Symbols: 67
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "ACTION_TO_STATES", 
    "AdditionalRewardsTooltip", 
    "AwardNotificationBase", 
    "ButtonActionType", 
    "EVENT_BUS_SCOPE", 
    "GuestTooltip", 
    "HOReceivingAwards", 
    "IItemsCache", 
    "InitialNotificationEvent", 
    "NyGiftMachineTokenTooltip", 
    "NyMarketplaceTokenTooltip", 
    "R", 
    "ReceivingRewardsModel", 
    "_FIRST_LVL", 
    "absolute_import", 
    "backportTooltipDecorator", 
    "bonusesSortOrder", 
    "customSplitBonuses", 
    "dependency", 
    "events", 
    "findFirst", 
    "first", 
    "fromRawBonusesToBonuses", 
    "g_currentVehicle", 
    "g_eventBus", 
    "getButtonAction", 
    "getChallengeBonusPacker", 
    "isAcceptableState", 
    "isPlayerAccount", 
    "splitHugeBonuses"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip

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

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip._fillBonusesArray

- Kind: method
- Signature: (bonusModels, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bonusModels", 
      "array"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/additional_rewards_tooltip.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip._getHeader

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/additional_rewards_tooltip.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip._getHeaderCount

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/additional_rewards_tooltip.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip._getHeaderWithCount

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/additional_rewards_tooltip.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip._onLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "packedBonuses", 
      "showCount"
    ], 
    "code_flags": 79, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/impl/lobby/tooltips/additional_rewards_tooltip.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip"
}

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AwardNotificationBase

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

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AwardNotificationBase._fillRewardsList

- Kind: method
- Signature: (self, rewardsList, bonuses, sortMethod, packer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AwardNotificationBase", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AwardNotificationBase._onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AwardNotificationBase", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ButtonActionType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "TOEVENT", 
    "TOGIFTMACHINE", 
    "TOMARKERTPLACE", 
    "TOREWARDS", 
    "TOSACKOWNER", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.GuestTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_GuestTooltip__getGuestType", 
    "_GuestTooltip__guestType", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.GuestTooltip._GuestTooltip__getGuestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.GuestTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/tooltips/guest_tooltip.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.GuestTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.GuestTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/tooltips/guest_tooltip.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.GuestTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.GuestTooltip"
}

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_HOReceivingAwards__getRewardsAwards", 
    "_HOReceivingAwards__itemsCache", 
    "_HOReceivingAwards__processVehicleChange", 
    "_HOReceivingAwards__setRewards", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canNavigate", 
    "_getEvents", 
    "_onClick", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards._HOReceivingAwards__getRewardsAwards

- Kind: method
- Signature: (self, level, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "level", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/receiving_awards.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards._HOReceivingAwards__processVehicleChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/receiving_awards.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards._HOReceivingAwards__setRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/receiving_awards.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards._canNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/receiving_awards.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/receiving_awards.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards._onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/receiving_awards.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/receiving_awards.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/receiving_awards.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/receiving_awards.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards"
}

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache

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

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache"
}

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache"
}

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache"
}

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.InitialNotificationEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "INITIAL_NOTIFICATION_SHOWN"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.NyGiftMachineTokenTooltip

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
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.NyGiftMachineTokenTooltip._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.NyGiftMachineTokenTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/tooltips/ny_gift_machine_token_tooltip.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.NyGiftMachineTokenTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.NyGiftMachineTokenTooltip"
}

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.NyMarketplaceTokenTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/notifications/receiving_rewards_model.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel.getButtonAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/notifications/receiving_rewards_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel.getHugeRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/notifications/receiving_rewards_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel.getIsButtonDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/notifications/receiving_rewards_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel.getLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/notifications/receiving_rewards_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel.getRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/notifications/receiving_rewards_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel.hugeRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel"
}

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel.rewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel"
}

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel.setButtonAction

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/notifications/receiving_rewards_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel.setIsButtonDisabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/notifications/receiving_rewards_model.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel.setLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/gen/view_models/views/lobby/holiday_ops/notifications/receiving_rewards_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards._FIRST_LVL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.backportTooltipDecorator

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

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.bonusesSortOrder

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

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.customSplitBonuses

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
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "function_or_None", 
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.first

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

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.fromRawBonusesToBonuses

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

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.getButtonAction

- Kind: function
- Signature: (level, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "level", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/action_helper.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.getChallengeBonusPacker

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
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.isAcceptableState

- Kind: function
- Signature: (prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "prbEntity"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/notifications_utils.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.isPlayerAccount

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
    "filename": "scripts/client/helpers/__init__.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.splitHugeBonuses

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

- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip._fillBonusesArray (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip._getHeader (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip._getHeaderCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip._getHeaderWithCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AwardNotificationBase — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AwardNotificationBase._fillRewardsList (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AwardNotificationBase — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AwardNotificationBase._onClick (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AwardNotificationBase — INHERITS → holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ButtonActionType — INHERITS → enum.Enum (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.GuestTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.GuestTooltip._GuestTooltip__getGuestType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.GuestTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.GuestTooltip._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.GuestTooltip — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.GuestTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.GuestTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards._HOReceivingAwards__getRewardsAwards (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards._HOReceivingAwards__processVehicleChange (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards._HOReceivingAwards__setRewards (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards._canNavigate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards._onClick (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards._update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards.createToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards — INHERITS → holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.AwardNotificationBase (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache.update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache.items (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.InitialNotificationEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.NyGiftMachineTokenTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.NyGiftMachineTokenTooltip._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.NyGiftMachineTokenTooltip — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.NyGiftMachineTokenTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.NyGiftMachineTokenTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.NyMarketplaceTokenTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel.getButtonAction (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel.getHugeRewardsType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel.getIsButtonDisabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel.getRewardsType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel.setButtonAction (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel.setIsButtonDisabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel.setLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel.hugeRewards (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel.rewards (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel — INHERITS → gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards — IMPORTS → gui.shared.events (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:54:59Z | runtime_introspection | Read-only REPL inventory: 67 symbols and 56 relationships.
