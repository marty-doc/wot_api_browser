# gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification runtime API

- Module: gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:08Z
- Symbols: 41
- Resources: 0

## Runtime symbols

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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
  "attribute_count": 9, 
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
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.AwardsManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "rewards", 
      "ctx", 
      "reverse"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/challenges/challenges_award_manager.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.AwardsManager.composeVisibleBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.AwardsManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "rewards", 
      "ctx", 
      "reverse"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/challenges/challenges_award_manager.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.AwardsManager.finalize

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.AwardsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_award_manager.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.AwardsManager.hideInvisible

- Kind: method
- Signature: (cls, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.AwardsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_award_manager.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.AwardsManager.init

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.AwardsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_award_manager.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.AwardsManager.sortBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.AwardsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonuses", 
      "reverse"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/challenges/challenges_award_manager.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.AwardsManager.sortMergeBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.AwardsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonuses", 
      "reverse"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/challenges/challenges_award_manager.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.AwardsManager.sortVisibleBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.AwardsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonuses", 
      "reverse"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/challenges/challenges_award_manager.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/challenges/notifications/challenges_mission_completed_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedModel.getMissionID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/challenges/notifications/challenges_mission_completed_model.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedModel.getRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/challenges/notifications/challenges_mission_completed_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedModel.getRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/challenges/notifications/challenges_mission_completed_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedModel.setMissionID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/challenges/notifications/challenges_mission_completed_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedModel.setRewards

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/challenges/notifications/challenges_mission_completed_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedNotification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/challenges/notifications/challenges_mission_completed_notification.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedNotification._ChallengesMissionCompletedNotification__setRewards

- Kind: method
- Signature: (self, rewardsData, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedNotification", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rewardsData", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/challenges/notifications/challenges_mission_completed_notification.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedNotification._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/challenges/notifications/challenges_mission_completed_notification.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedNotification._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/challenges/notifications/challenges_mission_completed_notification.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedNotification.createToolTip

- Kind: method
- Signature: (self, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedNotification", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/view_wrappers.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedNotification.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedNotification", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_decorators.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedNotification.getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.ChallengesMissionCompletedNotification", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/challenges/notifications/challenges_mission_completed_notification.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase._NotificationBase__updatePrebattleControls

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase", 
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

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase._canNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase", 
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

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase._closeNotificationCenter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase", 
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

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase", 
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

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase", 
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

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase._getPayload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase", 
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

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase", 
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

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.NotificationBase", 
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
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/common/view_wrappers.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.createTooltipContentDecorator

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
    "filename": "scripts/client/gui/challenges/challenges_decorators.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.getChallengesBonusPacker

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
    "filename": "scripts/client/gui/challenges/challenges_bonuses_packers.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.packBonusModelAndTooltipData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "bonuses", 
      "bonusModelsList", 
      "tooltipData", 
      "packer", 
      "showAttachmentsSets"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/common/view_helpers.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.notifications.challenges_mission_completed_notification.showChallenges

- Kind: function
- Signature: (challengeID=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "challengeID"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/server_events/events_dispatcher.py", 
    "first_line": 279, 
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

- 2026-12-17T12:19:08Z | runtime_introspection | Read-only REPL inventory: 41 symbols and 36 relationships.
