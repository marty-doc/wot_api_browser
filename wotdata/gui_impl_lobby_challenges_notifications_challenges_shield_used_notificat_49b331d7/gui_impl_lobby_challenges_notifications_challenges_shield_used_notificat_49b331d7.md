# gui.impl.lobby.challenges.notifications.challenges_shield_used_notification runtime API

- Module: gui.impl.lobby.challenges.notifications.challenges_shield_used_notification
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:23:20Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### gui.impl.lobby.challenges.notifications.challenges_shield_used_notification

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ChallengesShieldUsedModel", 
    "ChallengesShieldUsedNotification", 
    "NotificationBase", 
    "absolute_import", 
    "showChallenges"
  ]
}

### gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getAttempts", 
    "getMissionID", 
    "onClick", 
    "setAttempts", 
    "setMissionID"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel"
  ]
}

### gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedModel"
}

### gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedModel.getAttempts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedModel"
}

### gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedModel.getMissionID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedModel"
}

### gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedModel.setAttempts

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedModel"
}

### gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedModel.setMissionID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedModel"
}

### gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedNotification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_ChallengesShieldUsedNotification__onClick", 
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

### gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedNotification._ChallengesShieldUsedNotification__onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedNotification"
}

### gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedNotification._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedNotification"
}

### gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedNotification._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedNotification"
}

### gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedNotification.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedNotification"
}

### gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_NotificationBase__updatePrebattleControls", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canNavigate", 
    "_closeNotificationCenter", 
    "_finalize", 
    "_getEvents", 
    "_getPayload", 
    "_isPopUp", 
    "_linkageData", 
    "_onLoading", 
    "_update", 
    "linkageData"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase._NotificationBase__updatePrebattleControls

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase"
}

### gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase._canNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase"
}

### gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase._closeNotificationCenter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase"
}

### gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase"
}

### gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase"
}

### gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase._getPayload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase"
}

### gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase"
}

### gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase"
}

### gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase.linkageData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase"
}

### gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.showChallenges

- Kind: function
- Signature: (challengeID=)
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

- gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedModel — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedModel._initialize (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedModel — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedModel.getAttempts (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedModel — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedModel.getMissionID (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedModel — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedModel.setAttempts (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedModel — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedModel.setMissionID (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedModel — INHERITS → gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel (Runtime class __bases__)
- gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedNotification — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedNotification._ChallengesShieldUsedNotification__onClick (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedNotification — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedNotification._getEvents (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedNotification — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedNotification._update (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedNotification — DECLARES_PROPERTY → gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedNotification.viewModel (Runtime property descriptor)
- gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.ChallengesShieldUsedNotification — INHERITS → gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase._NotificationBase__updatePrebattleControls (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase._canNavigate (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase._closeNotificationCenter (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase._finalize (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase._getEvents (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase._getPayload (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase._onLoading (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase._update (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase — DECLARES_PROPERTY → gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase.linkageData (Runtime property descriptor)
- gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.challenges.notifications.challenges_shield_used_notification.NotificationBase — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:54:45Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 22 relationships.
