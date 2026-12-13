# gui.impl.lobby.seniority_awards runtime API

- Module: gui.impl.lobby.seniority_awards
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:41Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### gui.impl.lobby.seniority_awards

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "AvailableTokensNotification", 
    "GFNotificationTemplates", 
    "ManualClaimNotification", 
    "R", 
    "VehicleSelectionNotification", 
    "absolute_import", 
    "notifications", 
    "registerGamefaceNotifications", 
    "seniority_awards_bonuses_packers", 
    "seniority_awards_helper", 
    "seniority_awards_sounds", 
    "seniority_awards_vehicles_view", 
    "seniority_reward_award_view", 
    "tooltip"
  ]
}

### gui.impl.lobby.seniority_awards.AvailableTokensNotification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_AvailableTokensNotification__getTimeLeft", 
    "_AvailableTokensNotification__onClick", 
    "_AvailableTokensNotification__onClose", 
    "_AvailableTokensNotification__seniorityAwardsController", 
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

### gui.impl.lobby.seniority_awards.AvailableTokensNotification._AvailableTokensNotification__getTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.AvailableTokensNotification"
}

### gui.impl.lobby.seniority_awards.AvailableTokensNotification._AvailableTokensNotification__onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.AvailableTokensNotification"
}

### gui.impl.lobby.seniority_awards.AvailableTokensNotification._AvailableTokensNotification__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.AvailableTokensNotification"
}

### gui.impl.lobby.seniority_awards.AvailableTokensNotification._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.AvailableTokensNotification"
}

### gui.impl.lobby.seniority_awards.AvailableTokensNotification._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.AvailableTokensNotification"
}

### gui.impl.lobby.seniority_awards.AvailableTokensNotification.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.AvailableTokensNotification"
}

### gui.impl.lobby.seniority_awards.GFNotificationTemplates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CHALLENGES_CHALLENGE_COMPLETED_NOTIFICATION", 
    "CHALLENGES_FAIL_NOTIFICATION", 
    "CHALLENGES_MISSION_COMPLETED_NOTIFICATION", 
    "CHALLENGES_SHIELD_USED_NOTIFICATION", 
    "CHALLENGES_START_NOTIFICATION", 
    "FREE_XP_VEHICLE_OBTAINED_NOTIFICATION", 
    "SENIORITY_AWARD_MANUAL_CLAIM_NOTIFICATION", 
    "SENIORITY_AWARD_TOKENS_NOTIFICATION", 
    "SENIORITY_AWARD_VEHICLE_SELECTION_NOTIFICATION", 
    "SKILL_TREE_PERK_AVAILABLE_NOTIFICATION", 
    "TEST_GF_NOTIFICATION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.seniority_awards.ManualClaimNotification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_ManualClaimNotification__onClick", 
    "_ManualClaimNotification__onClose", 
    "_ManualClaimNotification__seniorityAwardsController", 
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

### gui.impl.lobby.seniority_awards.ManualClaimNotification._ManualClaimNotification__onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.ManualClaimNotification"
}

### gui.impl.lobby.seniority_awards.ManualClaimNotification._ManualClaimNotification__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.ManualClaimNotification"
}

### gui.impl.lobby.seniority_awards.ManualClaimNotification._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.ManualClaimNotification"
}

### gui.impl.lobby.seniority_awards.ManualClaimNotification._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.ManualClaimNotification"
}

### gui.impl.lobby.seniority_awards.ManualClaimNotification.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.ManualClaimNotification"
}

### gui.impl.lobby.seniority_awards.VehicleSelectionNotification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_VehicleSelectionNotification__onClick", 
    "_VehicleSelectionNotification__onClose", 
    "_VehicleSelectionNotification__seniorityAwardsController", 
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

### gui.impl.lobby.seniority_awards.VehicleSelectionNotification._VehicleSelectionNotification__onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.VehicleSelectionNotification"
}

### gui.impl.lobby.seniority_awards.VehicleSelectionNotification._VehicleSelectionNotification__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.VehicleSelectionNotification"
}

### gui.impl.lobby.seniority_awards.VehicleSelectionNotification._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.VehicleSelectionNotification"
}

### gui.impl.lobby.seniority_awards.VehicleSelectionNotification._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.VehicleSelectionNotification"
}

### gui.impl.lobby.seniority_awards.VehicleSelectionNotification.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.VehicleSelectionNotification"
}

### gui.impl.lobby.seniority_awards.registerGamefaceNotifications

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

- gui.impl.lobby.seniority_awards.AvailableTokensNotification — DECLARES_METHOD → gui.impl.lobby.seniority_awards.AvailableTokensNotification._AvailableTokensNotification__getTimeLeft (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.AvailableTokensNotification — DECLARES_METHOD → gui.impl.lobby.seniority_awards.AvailableTokensNotification._AvailableTokensNotification__onClick (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.AvailableTokensNotification — DECLARES_METHOD → gui.impl.lobby.seniority_awards.AvailableTokensNotification._AvailableTokensNotification__onClose (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.AvailableTokensNotification — DECLARES_METHOD → gui.impl.lobby.seniority_awards.AvailableTokensNotification._getEvents (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.AvailableTokensNotification — DECLARES_METHOD → gui.impl.lobby.seniority_awards.AvailableTokensNotification._update (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.AvailableTokensNotification — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.AvailableTokensNotification.viewModel (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.AvailableTokensNotification — INHERITS → gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.GFNotificationTemplates — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.ManualClaimNotification — DECLARES_METHOD → gui.impl.lobby.seniority_awards.ManualClaimNotification._ManualClaimNotification__onClick (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.ManualClaimNotification — DECLARES_METHOD → gui.impl.lobby.seniority_awards.ManualClaimNotification._ManualClaimNotification__onClose (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.ManualClaimNotification — DECLARES_METHOD → gui.impl.lobby.seniority_awards.ManualClaimNotification._getEvents (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.ManualClaimNotification — DECLARES_METHOD → gui.impl.lobby.seniority_awards.ManualClaimNotification._update (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.ManualClaimNotification — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.ManualClaimNotification.viewModel (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.ManualClaimNotification — INHERITS → gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.VehicleSelectionNotification — DECLARES_METHOD → gui.impl.lobby.seniority_awards.VehicleSelectionNotification._VehicleSelectionNotification__onClick (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.VehicleSelectionNotification — DECLARES_METHOD → gui.impl.lobby.seniority_awards.VehicleSelectionNotification._VehicleSelectionNotification__onClose (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.VehicleSelectionNotification — DECLARES_METHOD → gui.impl.lobby.seniority_awards.VehicleSelectionNotification._getEvents (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.VehicleSelectionNotification — DECLARES_METHOD → gui.impl.lobby.seniority_awards.VehicleSelectionNotification._update (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.VehicleSelectionNotification — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.VehicleSelectionNotification.viewModel (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.VehicleSelectionNotification — INHERITS → gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- gui.impl.lobby.seniority_awards — IMPORTS → gui.impl.lobby.seniority_awards.notifications (Runtime module namespace reference)
- gui.impl.lobby.seniority_awards — IMPORTS → gui.impl.lobby.seniority_awards.seniority_awards_bonuses_packers (Runtime module namespace reference)
- gui.impl.lobby.seniority_awards — IMPORTS → gui.impl.lobby.seniority_awards.seniority_awards_helper (Runtime module namespace reference)
- gui.impl.lobby.seniority_awards — IMPORTS → gui.impl.lobby.seniority_awards.seniority_awards_sounds (Runtime module namespace reference)
- gui.impl.lobby.seniority_awards — IMPORTS → gui.impl.lobby.seniority_awards.seniority_awards_vehicles_view (Runtime module namespace reference)
- gui.impl.lobby.seniority_awards — IMPORTS → gui.impl.lobby.seniority_awards.seniority_reward_award_view (Runtime module namespace reference)
- gui.impl.lobby.seniority_awards — IMPORTS → gui.impl.lobby.seniority_awards.tooltip (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T23:02:09Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 27 relationships.
