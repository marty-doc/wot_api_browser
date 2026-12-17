# gui.impl.gen.view_models.views.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_model runtime API

- Module: gui.impl.gen.view_models.views.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_model
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:13:40Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### gui.impl.gen.view_models.views.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_model

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "FreeXpVehicleObtainedModel", 
    "NotificationBaseModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_model.FreeXpVehicleObtainedModel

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

### gui.impl.gen.view_models.views.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_model.FreeXpVehicleObtainedModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_model.FreeXpVehicleObtainedModel", 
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

### gui.impl.gen.view_models.views.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_model.NotificationBaseModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getIsPopUp", 
    "setIsPopUp"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_model.NotificationBaseModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_model.NotificationBaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/notification_base_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_model.NotificationBaseModel.getIsPopUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_model.NotificationBaseModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/notification_base_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_model.NotificationBaseModel.setIsPopUp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_model.NotificationBaseModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/notification_base_model.py", 
    "first_line": 25, 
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

- gui.impl.gen.view_models.views.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_model.FreeXpVehicleObtainedModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_model.FreeXpVehicleObtainedModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_model.FreeXpVehicleObtainedModel — INHERITS → gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_model.NotificationBaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_model.NotificationBaseModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_model.NotificationBaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_model.NotificationBaseModel.getIsPopUp (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_model.NotificationBaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_model.NotificationBaseModel.setIsPopUp (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.currency_reserves.notifications.free_xp_vehicle_obtained_model.NotificationBaseModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:13:40Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.
