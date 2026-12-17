# gui.impl.lobby.currency_reserves runtime API

- Module: gui.impl.lobby.currency_reserves
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:16Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### gui.impl.lobby.currency_reserves

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "FreeXPVehicleObtainedNotification", 
    "GFNotificationTemplates", 
    "R", 
    "absolute_import", 
    "currency_reserves_view", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getStateMachineRegistrators", 
    "getViewSettings", 
    "helpers", 
    "notifications", 
    "registerGamefaceNotifications", 
    "states"
  ]
}

### gui.impl.lobby.currency_reserves.FreeXPVehicleObtainedNotification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_FreeXPVehicleObtainedNotification__onClick", 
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

### gui.impl.lobby.currency_reserves.FreeXPVehicleObtainedNotification._FreeXPVehicleObtainedNotification__onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.FreeXPVehicleObtainedNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/currency_reserves/notifications/free_xp_vehicle_obtained_notification.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.FreeXPVehicleObtainedNotification._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.FreeXPVehicleObtainedNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/currency_reserves/notifications/free_xp_vehicle_obtained_notification.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.FreeXPVehicleObtainedNotification._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.FreeXPVehicleObtainedNotification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/currency_reserves/notifications/free_xp_vehicle_obtained_notification.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.FreeXPVehicleObtainedNotification.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.FreeXPVehicleObtainedNotification"
}

### gui.impl.lobby.currency_reserves.GFNotificationTemplates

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

### gui.impl.lobby.currency_reserves.getBusinessHandlers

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
    "filename": "scripts/client/gui/impl/lobby/currency_reserves/__init__.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.getContextMenuHandlers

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
    "filename": "scripts/client/gui/impl/lobby/currency_reserves/__init__.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.getStateMachineRegistrators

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
    "filename": "scripts/client/gui/impl/lobby/currency_reserves/__init__.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.getViewSettings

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
    "filename": "scripts/client/gui/impl/lobby/currency_reserves/__init__.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.registerGamefaceNotifications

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

- gui.impl.lobby.currency_reserves.FreeXPVehicleObtainedNotification — DECLARES_METHOD → gui.impl.lobby.currency_reserves.FreeXPVehicleObtainedNotification._FreeXPVehicleObtainedNotification__onClick (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.FreeXPVehicleObtainedNotification — DECLARES_METHOD → gui.impl.lobby.currency_reserves.FreeXPVehicleObtainedNotification._getEvents (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.FreeXPVehicleObtainedNotification — DECLARES_METHOD → gui.impl.lobby.currency_reserves.FreeXPVehicleObtainedNotification._update (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.FreeXPVehicleObtainedNotification — DECLARES_PROPERTY → gui.impl.lobby.currency_reserves.FreeXPVehicleObtainedNotification.viewModel (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.FreeXPVehicleObtainedNotification — INHERITS → gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.GFNotificationTemplates — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.currency_reserves — IMPORTS → gui.impl.lobby.currency_reserves.currency_reserves_view (Runtime module namespace reference)
- gui.impl.lobby.currency_reserves — IMPORTS → gui.impl.lobby.currency_reserves.helpers (Runtime module namespace reference)
- gui.impl.lobby.currency_reserves — IMPORTS → gui.impl.lobby.currency_reserves.notifications (Runtime module namespace reference)
- gui.impl.lobby.currency_reserves — IMPORTS → gui.impl.lobby.currency_reserves.states (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:16Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 10 relationships.
