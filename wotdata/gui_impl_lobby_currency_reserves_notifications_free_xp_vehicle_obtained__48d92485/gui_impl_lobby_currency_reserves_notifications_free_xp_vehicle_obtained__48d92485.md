# gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification runtime API

- Module: gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:20:18Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "FreeXPVehicleObtainedNotification", 
    "FreeXpVehicleObtainedModel", 
    "NotificationBase", 
    "absolute_import"
  ]
}

### gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.FreeXPVehicleObtainedNotification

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

### gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.FreeXPVehicleObtainedNotification._FreeXPVehicleObtainedNotification__onClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.FreeXPVehicleObtainedNotification", 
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

### gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.FreeXPVehicleObtainedNotification._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.FreeXPVehicleObtainedNotification", 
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

### gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.FreeXPVehicleObtainedNotification._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.FreeXPVehicleObtainedNotification", 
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

### gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.FreeXPVehicleObtainedNotification.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.FreeXPVehicleObtainedNotification"
}

### gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.FreeXpVehicleObtainedModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_initialize", 
    "onClick"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel"
  ]
}

### gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.FreeXpVehicleObtainedModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.FreeXpVehicleObtainedModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/currency_reserves/notifications/free_xp_vehicle_obtained_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.NotificationBase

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

### gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.NotificationBase._NotificationBase__updatePrebattleControls

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.NotificationBase", 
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

### gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.NotificationBase._canNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.NotificationBase", 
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

### gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.NotificationBase._closeNotificationCenter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.NotificationBase", 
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

### gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.NotificationBase._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.NotificationBase", 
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

### gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.NotificationBase._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.NotificationBase", 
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

### gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.NotificationBase._getPayload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.NotificationBase", 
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

### gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.NotificationBase._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.NotificationBase", 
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

### gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.NotificationBase._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.NotificationBase", 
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

### gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.NotificationBase.linkageData

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.NotificationBase"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.FreeXPVehicleObtainedNotification — DECLARES_METHOD → gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.FreeXPVehicleObtainedNotification._FreeXPVehicleObtainedNotification__onClick (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.FreeXPVehicleObtainedNotification — DECLARES_METHOD → gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.FreeXPVehicleObtainedNotification._getEvents (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.FreeXPVehicleObtainedNotification — DECLARES_METHOD → gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.FreeXPVehicleObtainedNotification._update (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.FreeXPVehicleObtainedNotification — DECLARES_PROPERTY → gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.FreeXPVehicleObtainedNotification.viewModel (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.FreeXPVehicleObtainedNotification — INHERITS → gui.impl.lobby.gf_notifications.notification_base.NotificationBase (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.FreeXpVehicleObtainedModel — DECLARES_METHOD → gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.FreeXpVehicleObtainedModel._initialize (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.FreeXpVehicleObtainedModel — INHERITS → gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.NotificationBase._NotificationBase__updatePrebattleControls (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.NotificationBase._canNavigate (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.NotificationBase._closeNotificationCenter (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.NotificationBase._finalize (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.NotificationBase._getEvents (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.NotificationBase._getPayload (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.NotificationBase._onLoading (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.NotificationBase — DECLARES_METHOD → gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.NotificationBase._update (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.NotificationBase — DECLARES_PROPERTY → gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.NotificationBase.linkageData (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.NotificationBase — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_notification.NotificationBase — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:20:18Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 18 relationships.
