# gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model runtime API

- Module: gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:17:18Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "NotificationBaseModel", 
    "PerkAvailableViewModel", 
    "VehicleModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.NotificationBaseModel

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

### gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.NotificationBaseModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.NotificationBaseModel", 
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

### gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.NotificationBaseModel.getIsPopUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.NotificationBaseModel", 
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

### gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.NotificationBaseModel.setIsPopUp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.NotificationBaseModel", 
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

### gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.PerkAvailableViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getIsDisabled", 
    "getVehicleType", 
    "onClose", 
    "onGoToProgression", 
    "setIsDisabled", 
    "vehicle"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.PerkAvailableViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.PerkAvailableViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/veh_skill_tree/notifications/perk_available_view_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.PerkAvailableViewModel.getIsDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.PerkAvailableViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/veh_skill_tree/notifications/perk_available_view_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.PerkAvailableViewModel.getVehicleType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.PerkAvailableViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/veh_skill_tree/notifications/perk_available_view_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.PerkAvailableViewModel.setIsDisabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.PerkAvailableViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/veh_skill_tree/notifications/perk_available_view_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.PerkAvailableViewModel.vehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.PerkAvailableViewModel"
}

### gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "AT_SPG", 
    "CHINA", 
    "COLLECTOR_VEHICLES_TAG", 
    "CZECH", 
    "EARN_CRYSTALS", 
    "FRANCE", 
    "GERMANY", 
    "HEAVY_TANK", 
    "ITALY", 
    "JAPAN", 
    "LIGHT_TANK", 
    "MEDIUM_TANK", 
    "POLAND", 
    "PREMIUM_IGR_TAG", 
    "PREMIUM_TAG", 
    "SPECIAL", 
    "SPG", 
    "SWEDEN", 
    "UK", 
    "USA", 
    "USSR", 
    "WOT_PLUS_TAG", 
    "_initialize", 
    "getIsPremium", 
    "getLongName", 
    "getName", 
    "getNation", 
    "getRoleKey", 
    "getTags", 
    "getTechName", 
    "getTier", 
    "getType", 
    "getVehicleCD", 
    "setIsPremium", 
    "setLongName", 
    "setName", 
    "setNation", 
    "setRoleKey", 
    "setTags", 
    "setTechName", 
    "setTier", 
    "setType", 
    "setVehicleCD"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel.getIsPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel.getLongName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel.getNation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel.getRoleKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel.getTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel.getTechName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel.getVehicleCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel.setIsPremium

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel.setLongName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel.setName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel.setNation

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel.setRoleKey

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel.setTags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel.setTechName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel.setTier

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel.setVehicleCD

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/common/vehicle_model.py", 
    "first_line": 153, 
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

- gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.NotificationBaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.NotificationBaseModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.NotificationBaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.NotificationBaseModel.getIsPopUp (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.NotificationBaseModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.NotificationBaseModel.setIsPopUp (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.NotificationBaseModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.PerkAvailableViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.PerkAvailableViewModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.PerkAvailableViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.PerkAvailableViewModel.getIsDisabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.PerkAvailableViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.PerkAvailableViewModel.getVehicleType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.PerkAvailableViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.PerkAvailableViewModel.setIsDisabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.PerkAvailableViewModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.PerkAvailableViewModel.vehicle (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.PerkAvailableViewModel — INHERITS → gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel.getIsPremium (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel.getLongName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel.getName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel.getNation (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel.getRoleKey (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel.getTags (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel.getTechName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel.getTier (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel.getType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel.getVehicleCD (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel.setIsPremium (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel.setLongName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel.setName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel.setNation (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel.setRoleKey (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel.setTags (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel.setTechName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel.setTier (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel.setType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel.setVehicleCD (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.veh_skill_tree.notifications.perk_available_view_model.VehicleModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:17:18Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 32 relationships.
