# gui.impl.lobby.challenges.notifications.challenges_start_notification runtime API

- Module: gui.impl.lobby.challenges.notifications.challenges_start_notification
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:08Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### gui.impl.lobby.challenges.notifications.challenges_start_notification

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ChallengesStartModel", 
    "ChallengesStartNotification", 
    "NotificationBase", 
    "absolute_import", 
    "showChallenges"
  ]
}

### gui.impl.lobby.challenges.notifications.challenges_start_notification.ChallengesStartModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_initialize", 
    "getFirst", 
    "onClick", 
    "setFirst"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel"
  ]
}

### gui.impl.lobby.challenges.notifications.challenges_start_notification.ChallengesStartModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_start_notification.ChallengesStartModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/challenges/notifications/challenges_start_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.notifications.challenges_start_notification.ChallengesStartModel.getFirst

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_start_notification.ChallengesStartModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/challenges/notifications/challenges_start_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.notifications.challenges_start_notification.ChallengesStartModel.setFirst

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_start_notification.ChallengesStartModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/challenges/notifications/challenges_start_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.challenges.notifications.challenges_start_notification.ChallengesStartNotification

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

### gui.impl.lobby.challenges.notifications.challenges_start_notification.ChallengesStartNotification._ChallengesStartNotification__onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_start_notification.ChallengesStartNotification", 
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

### gui.impl.lobby.challenges.notifications.challenges_start_notification.ChallengesStartNotification._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_start_notification.ChallengesStartNotification", 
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

### gui.impl.lobby.challenges.notifications.challenges_start_notification.ChallengesStartNotification._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_start_notification.ChallengesStartNotification", 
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

### gui.impl.lobby.challenges.notifications.challenges_start_notification.ChallengesStartNotification.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_start_notification.ChallengesStartNotification"
}

### gui.impl.lobby.challenges.notifications.challenges_start_notification.NotificationBase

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

### gui.impl.lobby.challenges.notifications.challenges_start_notification.NotificationBase._NotificationBase__updatePrebattleControls

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_start_notification.NotificationBase", 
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

### gui.impl.lobby.challenges.notifications.challenges_start_notification.NotificationBase._canNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_start_notification.NotificationBase", 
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

### gui.impl.lobby.challenges.notifications.challenges_start_notification.NotificationBase._closeNotificationCenter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_start_notification.NotificationBase", 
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

### gui.impl.lobby.challenges.notifications.challenges_start_notification.NotificationBase._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_start_notification.NotificationBase", 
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

### gui.impl.lobby.challenges.notifications.challenges_start_notification.NotificationBase._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_start_notification.NotificationBase", 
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

### gui.impl.lobby.challenges.notifications.challenges_start_notification.NotificationBase._getPayload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_start_notification.NotificationBase", 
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

### gui.impl.lobby.challenges.notifications.challenges_start_notification.NotificationBase._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_start_notification.NotificationBase", 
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

### gui.impl.lobby.challenges.notifications.challenges_start_notification.NotificationBase._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_start_notification.NotificationBase", 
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

### gui.impl.lobby.challenges.notifications.challenges_start_notification.NotificationBase.linkageData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.challenges.notifications.challenges_start_notification.NotificationBase"
}

### gui.impl.lobby.challenges.notifications.challenges_start_notification.showChallenges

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

- gui.impl.lobby.challenges.notifications.challenges_start_notification.ChallengesStartModel — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_start_notification.ChallengesStartModel._initialize (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_start_notification.ChallengesStartModel — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_start_notification.ChallengesStartModel.getFirst (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_start_notification.ChallengesStartModel — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_start_notification.ChallengesStartModel.setFirst (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_start_notification.ChallengesStartModel — INHERITS → gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel (Runtime class __bases__)
- gui.impl.lobby.challenges.notifications.challenges_start_notification.ChallengesStartNotification — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_start_notification.ChallengesStartNotification._ChallengesStartNotification__onClick (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_start_notification.ChallengesStartNotification — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_start_notification.ChallengesStartNotification._getEvents (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_start_notification.ChallengesStartNotification — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_start_notification.ChallengesStartNotification._update (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_start_notification.ChallengesStartNotification — DECLARES_PROPERTY → gui.impl.lobby.challenges.notifications.challenges_start_notification.ChallengesStartNotification.viewModel (Runtime property descriptor)
- gui.impl.lobby.challenges.notifications.challenges_start_notification.ChallengesStartNotification — INHERITS → gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- gui.impl.lobby.challenges.notifications.challenges_start_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_start_notification.NotificationBase._NotificationBase__updatePrebattleControls (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_start_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_start_notification.NotificationBase._canNavigate (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_start_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_start_notification.NotificationBase._closeNotificationCenter (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_start_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_start_notification.NotificationBase._finalize (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_start_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_start_notification.NotificationBase._getEvents (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_start_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_start_notification.NotificationBase._getPayload (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_start_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_start_notification.NotificationBase._onLoading (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_start_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.challenges.notifications.challenges_start_notification.NotificationBase._update (Runtime class dictionary)
- gui.impl.lobby.challenges.notifications.challenges_start_notification.NotificationBase — DECLARES_PROPERTY → gui.impl.lobby.challenges.notifications.challenges_start_notification.NotificationBase.linkageData (Runtime property descriptor)
- gui.impl.lobby.challenges.notifications.challenges_start_notification.NotificationBase — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.challenges.notifications.challenges_start_notification.NotificationBase — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:19:08Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 20 relationships.
