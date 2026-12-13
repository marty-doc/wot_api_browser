# one_time_gift.gui.impl.lobby runtime API

- Module: one_time_gift.gui.impl.lobby
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:51Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### one_time_gift.gui.impl.lobby

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "OTG_REWARD_AVAILABLE_NOTIFICATION", 
    "R", 
    "RewardAvailableNotificationView", 
    "absolute_import", 
    "awards", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getViewSettings", 
    "registerGamefaceNotifications", 
    "reward_available_notification_view", 
    "seniority_awards_vehicles_view", 
    "seniority_reward_award_view", 
    "tooltips", 
    "wdr_seniority_awards_event_banner"
  ]
}

### one_time_gift.gui.impl.lobby.OTG_REWARD_AVAILABLE_NOTIFICATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### one_time_gift.gui.impl.lobby.RewardAvailableNotificationView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_RewardAvailableNotificationView__onClaimReward", 
    "_RewardAvailableNotificationView__onClose", 
    "_RewardAvailableNotificationView__oneTimeGiftController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_update", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.gf_notifications.notification_base.NotificationBase"
  ]
}

### one_time_gift.gui.impl.lobby.RewardAvailableNotificationView._RewardAvailableNotificationView__onClaimReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.RewardAvailableNotificationView"
}

### one_time_gift.gui.impl.lobby.RewardAvailableNotificationView._RewardAvailableNotificationView__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.RewardAvailableNotificationView"
}

### one_time_gift.gui.impl.lobby.RewardAvailableNotificationView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.RewardAvailableNotificationView"
}

### one_time_gift.gui.impl.lobby.RewardAvailableNotificationView._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "one_time_gift.gui.impl.lobby.RewardAvailableNotificationView"
}

### one_time_gift.gui.impl.lobby.RewardAvailableNotificationView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.impl.lobby.RewardAvailableNotificationView"
}

### one_time_gift.gui.impl.lobby.getBusinessHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### one_time_gift.gui.impl.lobby.getContextMenuHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### one_time_gift.gui.impl.lobby.getViewSettings

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### one_time_gift.gui.impl.lobby.registerGamefaceNotifications

- Kind: function
- Signature: (gamefaceNotifications)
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

- one_time_gift.gui.impl.lobby.RewardAvailableNotificationView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.RewardAvailableNotificationView._RewardAvailableNotificationView__onClaimReward (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.RewardAvailableNotificationView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.RewardAvailableNotificationView._RewardAvailableNotificationView__onClose (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.RewardAvailableNotificationView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.RewardAvailableNotificationView._getEvents (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.RewardAvailableNotificationView — DECLARES_METHOD → one_time_gift.gui.impl.lobby.RewardAvailableNotificationView._update (Runtime class dictionary)
- one_time_gift.gui.impl.lobby.RewardAvailableNotificationView — DECLARES_PROPERTY → one_time_gift.gui.impl.lobby.RewardAvailableNotificationView.viewModel (Runtime property descriptor)
- one_time_gift.gui.impl.lobby.RewardAvailableNotificationView — INHERITS → gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- one_time_gift.gui.impl.lobby — IMPORTS → one_time_gift.gui.impl.lobby.awards (Runtime module namespace reference)
- one_time_gift.gui.impl.lobby — IMPORTS → one_time_gift.gui.impl.lobby.reward_available_notification_view (Runtime module namespace reference)
- one_time_gift.gui.impl.lobby — IMPORTS → one_time_gift.gui.impl.lobby.seniority_awards_vehicles_view (Runtime module namespace reference)
- one_time_gift.gui.impl.lobby — IMPORTS → one_time_gift.gui.impl.lobby.seniority_reward_award_view (Runtime module namespace reference)
- one_time_gift.gui.impl.lobby — IMPORTS → one_time_gift.gui.impl.lobby.tooltips (Runtime module namespace reference)
- one_time_gift.gui.impl.lobby — IMPORTS → one_time_gift.gui.impl.lobby.wdr_seniority_awards_event_banner (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:51Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 12 relationships.
