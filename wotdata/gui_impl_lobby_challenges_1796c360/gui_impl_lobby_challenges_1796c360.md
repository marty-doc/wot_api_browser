# gui.impl.lobby.challenges runtime API

- Module: gui.impl.lobby.challenges
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:05Z
- Symbols: 37
- Resources: 0

## Runtime symbols

### gui.impl.lobby.challenges

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "ChallengesChallengeCompletedNotification", 
    "ChallengesFailNotification", 
    "ChallengesMissionCompletedNotification", 
    "ChallengesShieldUsedNotification", 
    "ChallengesStartNotification", 
    "GFNotificationTemplates", 
    "R", 
    "absolute_import", 
    "info_view", 
    "notifications", 
    "registerGamefaceNotifications", 
    "views_helpers"
  ]
}

### gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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

### gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification._ChallengesChallengeCompletedNotification__onChallengesChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/challenges/notifications/challenges_challenge_completed_notification.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification._ChallengesChallengeCompletedNotification__onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/challenges/notifications/challenges_challenge_completed_notification.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification._ChallengesChallengeCompletedNotification__setRewards

- Kind: method
- Signature: (self, rewardsData, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rewardsData", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/challenges/notifications/challenges_challenge_completed_notification.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/challenges/notifications/challenges_challenge_completed_notification.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/challenges/notifications/challenges_challenge_completed_notification.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification.createToolTip

- Kind: method
- Signature: (self, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification", 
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

### gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification", 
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

### gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification.getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/challenges/notifications/challenges_challenge_completed_notification.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification"
}

### gui.impl.lobby.challenges.ChallengesFailNotification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_ChallengesFailNotification__onClick", 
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

### gui.impl.lobby.challenges.ChallengesFailNotification._ChallengesFailNotification__onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.ChallengesFailNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/challenges/notifications/challenges_fail_notification.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.ChallengesFailNotification._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.ChallengesFailNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/challenges/notifications/challenges_fail_notification.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.ChallengesFailNotification._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.ChallengesFailNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/challenges/notifications/challenges_fail_notification.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.ChallengesFailNotification.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.challenges.ChallengesFailNotification"
}

### gui.impl.lobby.challenges.ChallengesMissionCompletedNotification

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

### gui.impl.lobby.challenges.ChallengesMissionCompletedNotification._ChallengesMissionCompletedNotification__onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.ChallengesMissionCompletedNotification", 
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

### gui.impl.lobby.challenges.ChallengesMissionCompletedNotification._ChallengesMissionCompletedNotification__setRewards

- Kind: method
- Signature: (self, rewardsData, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.ChallengesMissionCompletedNotification", 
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

### gui.impl.lobby.challenges.ChallengesMissionCompletedNotification._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.ChallengesMissionCompletedNotification", 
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

### gui.impl.lobby.challenges.ChallengesMissionCompletedNotification._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.ChallengesMissionCompletedNotification", 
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

### gui.impl.lobby.challenges.ChallengesMissionCompletedNotification.createToolTip

- Kind: method
- Signature: (self, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.ChallengesMissionCompletedNotification", 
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

### gui.impl.lobby.challenges.ChallengesMissionCompletedNotification.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.ChallengesMissionCompletedNotification", 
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

### gui.impl.lobby.challenges.ChallengesMissionCompletedNotification.getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.ChallengesMissionCompletedNotification", 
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

### gui.impl.lobby.challenges.ChallengesMissionCompletedNotification.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.challenges.ChallengesMissionCompletedNotification"
}

### gui.impl.lobby.challenges.ChallengesShieldUsedNotification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### gui.impl.lobby.challenges.ChallengesShieldUsedNotification._ChallengesShieldUsedNotification__onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.ChallengesShieldUsedNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/challenges/notifications/challenges_shield_used_notification.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.ChallengesShieldUsedNotification._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.ChallengesShieldUsedNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/challenges/notifications/challenges_shield_used_notification.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.ChallengesShieldUsedNotification._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.ChallengesShieldUsedNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/challenges/notifications/challenges_shield_used_notification.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.ChallengesShieldUsedNotification.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.challenges.ChallengesShieldUsedNotification"
}

### gui.impl.lobby.challenges.ChallengesStartNotification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_ChallengesStartNotification__onClick", 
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

### gui.impl.lobby.challenges.ChallengesStartNotification._ChallengesStartNotification__onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.ChallengesStartNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/challenges/notifications/challenges_start_notification.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.ChallengesStartNotification._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.ChallengesStartNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/challenges/notifications/challenges_start_notification.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.ChallengesStartNotification._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.ChallengesStartNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/challenges/notifications/challenges_start_notification.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.ChallengesStartNotification.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.challenges.ChallengesStartNotification"
}

### gui.impl.lobby.challenges.GFNotificationTemplates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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

### gui.impl.lobby.challenges.registerGamefaceNotifications

- Kind: function
- Signature: (gamefaceNotifications)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "gamefaceNotifications"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/system_factory.py", 
    "first_line": 1036, 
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

- gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification — DECLARES_METHOD → gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification._ChallengesChallengeCompletedNotification__onChallengesChanged (Runtime class dictionary)
- gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification — DECLARES_METHOD → gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification._ChallengesChallengeCompletedNotification__onClick (Runtime class dictionary)
- gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification — DECLARES_METHOD → gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification._ChallengesChallengeCompletedNotification__setRewards (Runtime class dictionary)
- gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification — DECLARES_METHOD → gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification._getEvents (Runtime class dictionary)
- gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification — DECLARES_METHOD → gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification._update (Runtime class dictionary)
- gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification — DECLARES_METHOD → gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification.createToolTip (Runtime class dictionary)
- gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification — DECLARES_METHOD → gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification — DECLARES_METHOD → gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification — DECLARES_PROPERTY → gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification.viewModel (Runtime property descriptor)
- gui.impl.lobby.challenges.ChallengesChallengeCompletedNotification — INHERITS → gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- gui.impl.lobby.challenges.ChallengesFailNotification — DECLARES_METHOD → gui.impl.lobby.challenges.ChallengesFailNotification._ChallengesFailNotification__onClick (Runtime class dictionary)
- gui.impl.lobby.challenges.ChallengesFailNotification — DECLARES_METHOD → gui.impl.lobby.challenges.ChallengesFailNotification._getEvents (Runtime class dictionary)
- gui.impl.lobby.challenges.ChallengesFailNotification — DECLARES_METHOD → gui.impl.lobby.challenges.ChallengesFailNotification._update (Runtime class dictionary)
- gui.impl.lobby.challenges.ChallengesFailNotification — DECLARES_PROPERTY → gui.impl.lobby.challenges.ChallengesFailNotification.viewModel (Runtime property descriptor)
- gui.impl.lobby.challenges.ChallengesFailNotification — INHERITS → gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- gui.impl.lobby.challenges.ChallengesMissionCompletedNotification — DECLARES_METHOD → gui.impl.lobby.challenges.ChallengesMissionCompletedNotification._ChallengesMissionCompletedNotification__onClick (Runtime class dictionary)
- gui.impl.lobby.challenges.ChallengesMissionCompletedNotification — DECLARES_METHOD → gui.impl.lobby.challenges.ChallengesMissionCompletedNotification._ChallengesMissionCompletedNotification__setRewards (Runtime class dictionary)
- gui.impl.lobby.challenges.ChallengesMissionCompletedNotification — DECLARES_METHOD → gui.impl.lobby.challenges.ChallengesMissionCompletedNotification._getEvents (Runtime class dictionary)
- gui.impl.lobby.challenges.ChallengesMissionCompletedNotification — DECLARES_METHOD → gui.impl.lobby.challenges.ChallengesMissionCompletedNotification._update (Runtime class dictionary)
- gui.impl.lobby.challenges.ChallengesMissionCompletedNotification — DECLARES_METHOD → gui.impl.lobby.challenges.ChallengesMissionCompletedNotification.createToolTip (Runtime class dictionary)
- gui.impl.lobby.challenges.ChallengesMissionCompletedNotification — DECLARES_METHOD → gui.impl.lobby.challenges.ChallengesMissionCompletedNotification.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.challenges.ChallengesMissionCompletedNotification — DECLARES_METHOD → gui.impl.lobby.challenges.ChallengesMissionCompletedNotification.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.challenges.ChallengesMissionCompletedNotification — DECLARES_PROPERTY → gui.impl.lobby.challenges.ChallengesMissionCompletedNotification.viewModel (Runtime property descriptor)
- gui.impl.lobby.challenges.ChallengesMissionCompletedNotification — INHERITS → gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- gui.impl.lobby.challenges.ChallengesShieldUsedNotification — DECLARES_METHOD → gui.impl.lobby.challenges.ChallengesShieldUsedNotification._ChallengesShieldUsedNotification__onClick (Runtime class dictionary)
- gui.impl.lobby.challenges.ChallengesShieldUsedNotification — DECLARES_METHOD → gui.impl.lobby.challenges.ChallengesShieldUsedNotification._getEvents (Runtime class dictionary)
- gui.impl.lobby.challenges.ChallengesShieldUsedNotification — DECLARES_METHOD → gui.impl.lobby.challenges.ChallengesShieldUsedNotification._update (Runtime class dictionary)
- gui.impl.lobby.challenges.ChallengesShieldUsedNotification — DECLARES_PROPERTY → gui.impl.lobby.challenges.ChallengesShieldUsedNotification.viewModel (Runtime property descriptor)
- gui.impl.lobby.challenges.ChallengesShieldUsedNotification — INHERITS → gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- gui.impl.lobby.challenges.ChallengesStartNotification — DECLARES_METHOD → gui.impl.lobby.challenges.ChallengesStartNotification._ChallengesStartNotification__onClick (Runtime class dictionary)
- gui.impl.lobby.challenges.ChallengesStartNotification — DECLARES_METHOD → gui.impl.lobby.challenges.ChallengesStartNotification._getEvents (Runtime class dictionary)
- gui.impl.lobby.challenges.ChallengesStartNotification — DECLARES_METHOD → gui.impl.lobby.challenges.ChallengesStartNotification._update (Runtime class dictionary)
- gui.impl.lobby.challenges.ChallengesStartNotification — DECLARES_PROPERTY → gui.impl.lobby.challenges.ChallengesStartNotification.viewModel (Runtime property descriptor)
- gui.impl.lobby.challenges.ChallengesStartNotification — INHERITS → gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- gui.impl.lobby.challenges.GFNotificationTemplates — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.challenges — IMPORTS → gui.impl.lobby.challenges.info_view (Runtime module namespace reference)
- gui.impl.lobby.challenges — IMPORTS → gui.impl.lobby.challenges.notifications (Runtime module namespace reference)
- gui.impl.lobby.challenges — IMPORTS → gui.impl.lobby.challenges.views_helpers (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:19:05Z | runtime_introspection | Read-only REPL inventory: 37 symbols and 38 relationships.
