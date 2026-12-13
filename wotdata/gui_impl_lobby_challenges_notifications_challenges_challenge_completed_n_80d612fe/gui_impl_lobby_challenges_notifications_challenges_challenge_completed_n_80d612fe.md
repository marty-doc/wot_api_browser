# gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification runtime API

- Module: gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:23:20Z
- Symbols: 64
- Resources: 0

## Runtime symbols

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "AwardsManager", 
    "ChallengesChallengeCompletedModel", 
    "ChallengesChallengeCompletedNotification", 
    "IChallengesController", 
    "NotificationBase", 
    "absolute_import", 
    "createBackportTooltipDecorator", 
    "createTooltipContentDecorator", 
    "dependency", 
    "getChallengesBonusPacker", 
    "packBonusModelAndTooltipData", 
    "showChallenges"
  ]
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager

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

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager.composeBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager.composeVisibleBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager.finalize

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager.hideInvisible

- Kind: method
- Signature: (cls, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager.init

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager.sortBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager.sortMergeBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager.sortVisibleBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getAnyMissionsLeft", 
    "getChallengeName", 
    "getRewards", 
    "getRewardsType", 
    "onClick", 
    "setAnyMissionsLeft", 
    "setChallengeName", 
    "setRewards"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel"
  ]
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel.getAnyMissionsLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel.getChallengeName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel.getRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel.getRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel.setAnyMissionsLeft

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel.setChallengeName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel.setRewards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_ChallengesChallengeCompletedNotification__challenges", 
    "_ChallengesChallengeCompletedNotification__onChallengesChanged", 
    "_ChallengesChallengeCompletedNotification__onClick", 
    "_ChallengesChallengeCompletedNotification__setRewards", 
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

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification._ChallengesChallengeCompletedNotification__onChallengesChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification._ChallengesChallengeCompletedNotification__onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification._ChallengesChallengeCompletedNotification__setRewards

- Kind: method
- Signature: (self, rewardsData, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification.createToolTip

- Kind: method
- Signature: (self, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification.getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "activateChallenge", 
    "activeChallengeID", 
    "availableChallenges", 
    "challengesAvailableForCompletions", 
    "getChallenge", 
    "getChallengeProgress", 
    "getNearestChallengeFinishTime", 
    "getSoonEndingChallenges", 
    "getSoonEndingChallengesForCompletions", 
    "getSortedChallenges", 
    "getTimeToNearestChallengeEnd", 
    "getTimeToUpdateAvailableChallenges", 
    "isChallengeCompleted", 
    "isEnabled", 
    "isEnoughMoneyForRestart", 
    "iterChallenges", 
    "onActiveChallengeChanged", 
    "onChallengesClientUpdated", 
    "onChallengesSettingsChanged", 
    "restartChallenge", 
    "surrenderChallenge", 
    "systemConfig"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.activateChallenge

- Kind: method
- Signature: (self, challengeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.activeChallengeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.availableChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.challengesAvailableForCompletions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.getChallenge

- Kind: method
- Signature: (self, challengeId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.getChallengeProgress

- Kind: method
- Signature: (self, challengeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.getNearestChallengeFinishTime

- Kind: method
- Signature: (self, challenges)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.getSoonEndingChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.getSoonEndingChallengesForCompletions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.getSortedChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.getTimeToNearestChallengeEnd

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.getTimeToUpdateAvailableChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.isChallengeCompleted

- Kind: method
- Signature: (self, challenge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.isEnoughMoneyForRestart

- Kind: method
- Signature: (self, challenge)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.iterChallenges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.restartChallenge

- Kind: method
- Signature: (self, challengeID, isFree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.surrenderChallenge

- Kind: method
- Signature: (self, challengeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.systemConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase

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

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase._NotificationBase__updatePrebattleControls

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase._canNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase._closeNotificationCenter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase._getPayload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase.linkageData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase"
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.createBackportTooltipDecorator

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.createTooltipContentDecorator

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.getChallengesBonusPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.packBonusModelAndTooltipData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.showChallenges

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

- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager.composeBonuses (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager.composeVisibleBonuses (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager.finalize (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager.hideInvisible (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager.init (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager.sortBonuses (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager.sortMergeBonuses (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager.sortVisibleBonuses (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.AwardsManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel._initialize (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel.getAnyMissionsLeft (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel.getChallengeName (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel.getRewards (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel.getRewardsType (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel.setAnyMissionsLeft (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel.setChallengeName (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel.setRewards (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedModel — INHERITS → gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel (Runtime class __bases__)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification._ChallengesChallengeCompletedNotification__onChallengesChanged (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification._ChallengesChallengeCompletedNotification__onClick (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification._ChallengesChallengeCompletedNotification__setRewards (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification._getEvents (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification._update (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification.createToolTip (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification — DECLARES_PROPERTY → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification.viewModel (Runtime property descriptor)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.ChallengesChallengeCompletedNotification — INHERITS → gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.activateChallenge (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.availableChallenges (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.challengesAvailableForCompletions (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.getChallenge (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.getChallengeProgress (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.getNearestChallengeFinishTime (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.getSoonEndingChallenges (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.getSoonEndingChallengesForCompletions (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.getSortedChallenges (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.getTimeToNearestChallengeEnd (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.getTimeToUpdateAvailableChallenges (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.isChallengeCompleted (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.isEnoughMoneyForRestart (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.iterChallenges (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.restartChallenge (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.surrenderChallenge (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController — DECLARES_PROPERTY → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.activeChallengeID (Runtime property descriptor)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController — DECLARES_PROPERTY → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.isEnabled (Runtime property descriptor)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController — DECLARES_PROPERTY → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController.systemConfig (Runtime property descriptor)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.IChallengesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase._NotificationBase__updatePrebattleControls (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase._canNavigate (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase._closeNotificationCenter (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase._finalize (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase._getEvents (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase._getPayload (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase._onLoading (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase._update (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase — DECLARES_PROPERTY → gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase.linkageData (Runtime property descriptor)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification.NotificationBase — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.challenges.notifications.challenges_challenge_completed_notification — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:54:43Z | runtime_introspection | Read-only REPL inventory: 64 symbols and 60 relationships.
