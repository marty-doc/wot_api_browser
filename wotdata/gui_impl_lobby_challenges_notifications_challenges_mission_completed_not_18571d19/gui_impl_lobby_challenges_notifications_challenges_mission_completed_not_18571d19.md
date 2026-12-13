# gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification runtime API

- Module: gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:23:20Z
- Symbols: 41
- Resources: 0

## Runtime symbols

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "AwardsManager", 
    "ChallengesMissionCompletedModel", 
    "ChallengesMissionCompletedNotification", 
    "NotificationBase", 
    "absolute_import", 
    "createBackportTooltipDecorator", 
    "createTooltipContentDecorator", 
    "getChallengesBonusPacker", 
    "packBonusModelAndTooltipData", 
    "showChallenges"
  ]
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.AwardsManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_AwardsManager__bonusesLayout", 
    "composeBonuses", 
    "composeVisibleBonuses", 
    "finalize", 
    "hideInvisible", 
    "init", 
    "sortBonuses", 
    "sortMergeBonuses", 
    "sortVisibleBonuses"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.AwardsManager.composeBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.AwardsManager"
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.AwardsManager.composeVisibleBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.AwardsManager"
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.AwardsManager.finalize

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.AwardsManager"
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.AwardsManager.hideInvisible

- Kind: method
- Signature: (cls, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.AwardsManager"
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.AwardsManager.init

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.AwardsManager"
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.AwardsManager.sortBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.AwardsManager"
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.AwardsManager.sortMergeBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.AwardsManager"
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.AwardsManager.sortVisibleBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.AwardsManager"
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getMissionID", 
    "getRewards", 
    "getRewardsType", 
    "onClick", 
    "setMissionID", 
    "setRewards"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel"
  ]
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedModel"
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedModel.getMissionID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedModel"
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedModel.getRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedModel"
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedModel.getRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedModel"
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedModel.setMissionID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedModel"
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedModel.setRewards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedModel"
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedNotification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_ChallengesMissionCompletedNotification__onClick", 
    "_ChallengesMissionCompletedNotification__setRewards", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_update", 
    "createToolTip", 
    "createToolTipContent", 
    "getTooltipData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.gf_notifications.notification_base.NotificationBase"
  ]
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedNotification._ChallengesMissionCompletedNotification__onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedNotification"
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedNotification._ChallengesMissionCompletedNotification__setRewards

- Kind: method
- Signature: (self, rewardsData, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedNotification"
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedNotification._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedNotification"
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedNotification._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedNotification"
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedNotification.createToolTip

- Kind: method
- Signature: (self, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedNotification"
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedNotification.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedNotification"
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedNotification.getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedNotification"
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedNotification.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedNotification"
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase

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

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase._NotificationBase__updatePrebattleControls

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase"
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase._canNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase"
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase._closeNotificationCenter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase"
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase"
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase"
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase._getPayload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase"
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase"
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase"
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase.linkageData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase"
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.createBackportTooltipDecorator

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.createTooltipContentDecorator

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.getChallengesBonusPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.packBonusModelAndTooltipData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.showChallenges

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

- gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.AwardsManager — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.AwardsManager.composeBonuses (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.AwardsManager — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.AwardsManager.composeVisibleBonuses (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.AwardsManager — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.AwardsManager.finalize (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.AwardsManager — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.AwardsManager.hideInvisible (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.AwardsManager — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.AwardsManager.init (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.AwardsManager — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.AwardsManager.sortBonuses (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.AwardsManager — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.AwardsManager.sortMergeBonuses (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.AwardsManager — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.AwardsManager.sortVisibleBonuses (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.AwardsManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedModel — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedModel._initialize (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedModel — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedModel.getMissionID (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedModel — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedModel.getRewards (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedModel — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedModel.getRewardsType (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedModel — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedModel.setMissionID (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedModel — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedModel.setRewards (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedModel — INHERITS → gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel (Runtime class __bases__)
- gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedNotification — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedNotification._ChallengesMissionCompletedNotification__onClick (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedNotification — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedNotification._ChallengesMissionCompletedNotification__setRewards (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedNotification — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedNotification._getEvents (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedNotification — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedNotification._update (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedNotification — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedNotification.createToolTip (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedNotification — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedNotification.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedNotification — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedNotification.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedNotification — DECLARES_PROPERTY → gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedNotification.viewModel (Runtime property descriptor)
- gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedNotification — INHERITS → gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase._NotificationBase__updatePrebattleControls (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase._canNavigate (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase._closeNotificationCenter (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase._finalize (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase._getEvents (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase._getPayload (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase._onLoading (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase._update (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase — DECLARES_PROPERTY → gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase.linkageData (Runtime property descriptor)
- gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:54:43Z | runtime_introspection | Read-only REPL inventory: 41 symbols and 36 relationships.
