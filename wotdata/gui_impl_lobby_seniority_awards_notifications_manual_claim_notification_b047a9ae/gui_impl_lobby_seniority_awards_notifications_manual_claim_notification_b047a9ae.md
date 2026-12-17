# gui.impl.lobby.seniority_awards.notifications.manual_claim_notification runtime API

- Module: gui.impl.lobby.seniority_awards.notifications.manual_claim_notification
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:23:12Z
- Symbols: 61
- Resources: 0

## Runtime symbols

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ISeniorityAwardsController", 
    "ManualClaimModel", 
    "ManualClaimNotification", 
    "NotificationBase", 
    "RewardNotificationLogger", 
    "SeniorityAwardsLogSpaces", 
    "absolute_import", 
    "dependency"
  ]
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "claimReward", 
    "claimVehicleRewardTokenPattern", 
    "completedSeniorityAwardsQuests", 
    "config", 
    "getAvailableVehicleSelectionRewards", 
    "getCategoryForQuests", 
    "getSACoin", 
    "getSeniorityLevel", 
    "getTestGroupForQuests", 
    "getVehicleSelectionQuestReward", 
    "getVehicleSelectionRewards", 
    "getVehiclesForSelectionCount", 
    "isAvailable", 
    "isEligibleToReward", 
    "isEntryPointActive", 
    "isEntryPointEnabled", 
    "isNeedToShowNotificationBullet", 
    "isNeedToShowRewardNotification", 
    "isNotificationBlocked", 
    "isNotificationClockOn", 
    "isRewardReceived", 
    "isVehicleSelectionAvailable", 
    "isVehicleSelectionQuestCompleted", 
    "markRewardReceived", 
    "maxCategory", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onQuestsReceived", 
    "onUpdated", 
    "onVehicleSelectionChanged", 
    "pendingReminderTimestamp", 
    "rewardCategory", 
    "showRewardHangarNotification", 
    "testGroup", 
    "timeLeft", 
    "vehicleSelectionQuestPattern", 
    "vehicleSelectionQuestPrefix", 
    "vehicleSelectionToken", 
    "yearTier", 
    "yearsInGame"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.claimReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3735, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.claimVehicleRewardTokenPattern

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.completedSeniorityAwardsQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.getAvailableVehicleSelectionRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3727, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.getCategoryForQuests

- Kind: method
- Signature: (self, completedQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "completedQuests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3759, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.getSACoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.getSeniorityLevel

- Kind: method
- Signature: (completedQuests, regexp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "completedQuests", 
      "regexp"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.getTestGroupForQuests

- Kind: method
- Signature: (self, completedQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "completedQuests"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3755, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.getVehicleSelectionQuestReward

- Kind: method
- Signature: (self, vehicleRewardId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleRewardId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3731, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.getVehicleSelectionRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3723, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.getVehiclesForSelectionCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.isEligibleToReward

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.isEntryPointActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.isEntryPointEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.isNeedToShowNotificationBullet

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.isNeedToShowRewardNotification

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.isNotificationBlocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.isNotificationClockOn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.isRewardReceived

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.isVehicleSelectionAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.isVehicleSelectionQuestCompleted

- Kind: method
- Signature: (self, vehicleRewardId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleRewardId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.markRewardReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.maxCategory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.pendingReminderTimestamp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.rewardCategory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.showRewardHangarNotification

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.testGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.timeLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.vehicleSelectionQuestPattern

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.vehicleSelectionQuestPrefix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.vehicleSelectionToken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.yearTier

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.yearsInGame

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController"
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getIsDisabled", 
    "onClick", 
    "onClose", 
    "setIsDisabled"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel"
  ]
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/notifications/manual_claim_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimModel.getIsDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/notifications/manual_claim_model.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimModel.setIsDisabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/seniority_awards/notifications/manual_claim_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimNotification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimNotification._ManualClaimNotification__onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/notifications/manual_claim_notification.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimNotification._ManualClaimNotification__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/notifications/manual_claim_notification.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimNotification._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/notifications/manual_claim_notification.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimNotification._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/seniority_awards/notifications/manual_claim_notification.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimNotification.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimNotification"
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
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

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase._NotificationBase__updatePrebattleControls

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/gf_notifications/notification_base.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase._canNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/gf_notifications/notification_base.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase._closeNotificationCenter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/gf_notifications/notification_base.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/gf_notifications/notification_base.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/gf_notifications/notification_base.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase._getPayload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/gf_notifications/notification_base.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/gf_notifications/notification_base.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/gf_notifications/notification_base.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase.linkageData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase"
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.RewardNotificationLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "handleClickAction", 
    "handleDisplayedAction"
  ], 
  "bases": [
    "uilogging.seniority_awards.loggers.SeniorityAwardsMetricsLogger"
  ]
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.RewardNotificationLogger.handleClickAction

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.RewardNotificationLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.RewardNotificationLogger.handleDisplayedAction

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.RewardNotificationLogger", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/wotdecorators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.SeniorityAwardsLogSpaces

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "HANGAR", 
    "NOTIFICATION_CENTER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.claimReward (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.getAvailableVehicleSelectionRewards (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.getCategoryForQuests (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.getSACoin (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.getSeniorityLevel (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.getTestGroupForQuests (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.getVehicleSelectionQuestReward (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.getVehicleSelectionRewards (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.isVehicleSelectionQuestCompleted (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController — DECLARES_METHOD → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.markRewardReceived (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.claimVehicleRewardTokenPattern (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.completedSeniorityAwardsQuests (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.config (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.getVehiclesForSelectionCount (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.isAvailable (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.isEligibleToReward (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.isEntryPointActive (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.isEntryPointEnabled (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.isNeedToShowNotificationBullet (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.isNeedToShowRewardNotification (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.isNotificationBlocked (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.isNotificationClockOn (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.isRewardReceived (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.isVehicleSelectionAvailable (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.maxCategory (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.pendingReminderTimestamp (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.rewardCategory (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.showRewardHangarNotification (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.testGroup (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.timeLeft (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.vehicleSelectionQuestPattern (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.vehicleSelectionQuestPrefix (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.vehicleSelectionToken (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.yearTier (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController.yearsInGame (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ISeniorityAwardsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimModel._initialize (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimModel.getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimModel — DECLARES_METHOD → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimModel.setIsDisabled (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimModel — INHERITS → gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimNotification — DECLARES_METHOD → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimNotification._ManualClaimNotification__onClick (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimNotification — DECLARES_METHOD → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimNotification._ManualClaimNotification__onClose (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimNotification — DECLARES_METHOD → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimNotification._getEvents (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimNotification — DECLARES_METHOD → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimNotification._update (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimNotification — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimNotification.viewModel (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.ManualClaimNotification — INHERITS → gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase._NotificationBase__updatePrebattleControls (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase._canNavigate (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase._closeNotificationCenter (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase._finalize (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase._getEvents (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase._getPayload (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase._onLoading (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase._update (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase — DECLARES_PROPERTY → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase.linkageData (Runtime property descriptor)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.NotificationBase — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.RewardNotificationLogger — DECLARES_METHOD → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.RewardNotificationLogger.handleClickAction (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.RewardNotificationLogger — DECLARES_METHOD → gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.RewardNotificationLogger.handleDisplayedAction (Runtime class dictionary)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.RewardNotificationLogger — INHERITS → uilogging.seniority_awards.loggers.SeniorityAwardsMetricsLogger (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.SeniorityAwardsLogSpaces — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification.SeniorityAwardsLogSpaces — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.seniority_awards.notifications.manual_claim_notification — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:23:12Z | runtime_introspection | Read-only REPL inventory: 61 symbols and 63 relationships.
