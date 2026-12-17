# gui.impl.lobby.gf_notifications runtime API

- Module: gui.impl.lobby.gf_notifications
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:57Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### gui.impl.lobby.gf_notifications

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "GFNotificationInject", 
    "GFNotificationTemplates", 
    "NotificationBase", 
    "cache", 
    "constants", 
    "gf_notification_inject", 
    "notification_base", 
    "pushGFNotification", 
    "utils"
  ]
}

### gui.impl.lobby.gf_notifications.GFNotificationInject

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_makeInjectView"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor"
  ]
}

### gui.impl.lobby.gf_notifications.GFNotificationInject._makeInjectView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.gf_notifications.GFNotificationInject", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/gf_notifications/gf_notification_inject.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.gf_notifications.GFNotificationTemplates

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

### gui.impl.lobby.gf_notifications.NotificationBase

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

### gui.impl.lobby.gf_notifications.NotificationBase._NotificationBase__updatePrebattleControls

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.gf_notifications.NotificationBase", 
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

### gui.impl.lobby.gf_notifications.NotificationBase._canNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.gf_notifications.NotificationBase", 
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

### gui.impl.lobby.gf_notifications.NotificationBase._closeNotificationCenter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.gf_notifications.NotificationBase", 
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

### gui.impl.lobby.gf_notifications.NotificationBase._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.gf_notifications.NotificationBase", 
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

### gui.impl.lobby.gf_notifications.NotificationBase._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.gf_notifications.NotificationBase", 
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

### gui.impl.lobby.gf_notifications.NotificationBase._getPayload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.gf_notifications.NotificationBase", 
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

### gui.impl.lobby.gf_notifications.NotificationBase._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.gf_notifications.NotificationBase", 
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

### gui.impl.lobby.gf_notifications.NotificationBase._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.gf_notifications.NotificationBase", 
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

### gui.impl.lobby.gf_notifications.NotificationBase.linkageData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.gf_notifications.NotificationBase"
}

### gui.impl.lobby.gf_notifications.pushGFNotification

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.gf_notifications.GFNotificationInject — DECLARES_METHOD → gui.impl.lobby.gf_notifications.GFNotificationInject._makeInjectView (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.GFNotificationInject — INHERITS → gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor (Runtime class __bases__)
- gui.impl.lobby.gf_notifications.GFNotificationTemplates — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.gf_notifications.NotificationBase — DECLARES_METHOD → gui.impl.lobby.gf_notifications.NotificationBase._NotificationBase__updatePrebattleControls (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.NotificationBase — DECLARES_METHOD → gui.impl.lobby.gf_notifications.NotificationBase._canNavigate (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.NotificationBase — DECLARES_METHOD → gui.impl.lobby.gf_notifications.NotificationBase._closeNotificationCenter (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.NotificationBase — DECLARES_METHOD → gui.impl.lobby.gf_notifications.NotificationBase._finalize (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.NotificationBase — DECLARES_METHOD → gui.impl.lobby.gf_notifications.NotificationBase._getEvents (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.NotificationBase — DECLARES_METHOD → gui.impl.lobby.gf_notifications.NotificationBase._getPayload (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.NotificationBase — DECLARES_METHOD → gui.impl.lobby.gf_notifications.NotificationBase._onLoading (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.NotificationBase — DECLARES_METHOD → gui.impl.lobby.gf_notifications.NotificationBase._update (Runtime class dictionary)
- gui.impl.lobby.gf_notifications.NotificationBase — DECLARES_PROPERTY → gui.impl.lobby.gf_notifications.NotificationBase.linkageData (Runtime property descriptor)
- gui.impl.lobby.gf_notifications.NotificationBase — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.gf_notifications.NotificationBase — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.gf_notifications — IMPORTS → gui.impl.lobby.gf_notifications.cache (Runtime module namespace reference)
- gui.impl.lobby.gf_notifications — IMPORTS → gui.impl.lobby.gf_notifications.constants (Runtime module namespace reference)
- gui.impl.lobby.gf_notifications — IMPORTS → gui.impl.lobby.gf_notifications.gf_notification_inject (Runtime module namespace reference)
- gui.impl.lobby.gf_notifications — IMPORTS → gui.impl.lobby.gf_notifications.notification_base (Runtime module namespace reference)
- gui.impl.lobby.gf_notifications — IMPORTS → gui.impl.lobby.gf_notifications.utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:57Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 19 relationships.
