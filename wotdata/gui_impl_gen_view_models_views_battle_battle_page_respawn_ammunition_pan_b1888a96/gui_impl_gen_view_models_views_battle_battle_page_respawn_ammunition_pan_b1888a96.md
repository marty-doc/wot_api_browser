# gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model runtime API

- Module: gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:10:58Z
- Symbols: 57
- Resources: 0

## Runtime symbols

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "AmmunitionPanelViewModel", 
    "RespawnAmmunitionPanelViewModel", 
    "VehicleInfoModel"
  ]
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_initialize", 
    "ammunitionPanel", 
    "getAmmunitionPanelType", 
    "getIsDisabled", 
    "getIsMaintenanceEnabled", 
    "getIsReady", 
    "getLastSlotActionType", 
    "getRoleSkillSlotType", 
    "getVehicleCD", 
    "lastSlotAction", 
    "onEscKeyDown", 
    "roleSkillSlot", 
    "setIsDisabled", 
    "setIsMaintenanceEnabled", 
    "setIsReady", 
    "setVehicleCD"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/ammunition_panel_view_model.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel.ammunitionPanel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel"
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel.getAmmunitionPanelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/ammunition_panel_view_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel.getIsDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/ammunition_panel_view_model.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel.getIsMaintenanceEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/ammunition_panel_view_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel.getIsReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/ammunition_panel_view_model.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel.getLastSlotActionType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/ammunition_panel_view_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel.getRoleSkillSlotType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/ammunition_panel_view_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel.getVehicleCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/ammunition_panel_view_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel.lastSlotAction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel"
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel.roleSkillSlot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel"
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel.setIsDisabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/ammunition_panel_view_model.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel.setIsMaintenanceEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/ammunition_panel_view_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel.setIsReady

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/ammunition_panel_view_model.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel.setVehicleCD

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/ammunition_panel_view_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.RespawnAmmunitionPanelViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getVehicleInfoType", 
    "vehicleInfo"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_panel_view_model.AmmunitionPanelViewModel"
  ]
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.RespawnAmmunitionPanelViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.RespawnAmmunitionPanelViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/battle_page/respawn_ammunition_panel_view_model.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.RespawnAmmunitionPanelViewModel.getVehicleInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.RespawnAmmunitionPanelViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/battle/battle_page/respawn_ammunition_panel_view_model.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.RespawnAmmunitionPanelViewModel.vehicleInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.RespawnAmmunitionPanelViewModel"
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "_initialize", 
    "getFromWotPlus", 
    "getInventoryId", 
    "getIsElite", 
    "getIsPremium", 
    "getRentLeftBattles", 
    "getRentLeftTime", 
    "getRentLeftWins", 
    "getState", 
    "getTags", 
    "getVehicleId", 
    "getVehicleLongName", 
    "getVehicleLvl", 
    "getVehicleName", 
    "getVehicleNation", 
    "getVehicleRole", 
    "getVehicleShortName", 
    "getVehicleType", 
    "setFromWotPlus", 
    "setInventoryId", 
    "setIsElite", 
    "setIsPremium", 
    "setRentLeftBattles", 
    "setRentLeftTime", 
    "setRentLeftWins", 
    "setState", 
    "setTags", 
    "setVehicleId", 
    "setVehicleLongName", 
    "setVehicleLvl", 
    "setVehicleName", 
    "setVehicleNation", 
    "setVehicleRole", 
    "setVehicleShortName", 
    "setVehicleType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.getFromWotPlus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.getInventoryId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.getIsElite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.getIsPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.getRentLeftBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.getRentLeftTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.getRentLeftWins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.getTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.getVehicleId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.getVehicleLongName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.getVehicleLvl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.getVehicleName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.getVehicleNation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.getVehicleRole

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.getVehicleShortName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.getVehicleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.setFromWotPlus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.setInventoryId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.setIsElite

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.setIsPremium

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.setRentLeftBattles

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.setRentLeftTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.setRentLeftWins

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.setTags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.setVehicleId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.setVehicleLongName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.setVehicleLvl

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.setVehicleName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.setVehicleNation

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.setVehicleRole

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.setVehicleShortName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.setVehicleType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/common/vehicle_info_model.py", 
    "first_line": 89, 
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

- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel.getAmmunitionPanelType (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel.getIsDisabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel.getIsMaintenanceEnabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel.getIsReady (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel.getLastSlotActionType (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel.getRoleSkillSlotType (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel.getVehicleCD (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel.setIsDisabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel.setIsMaintenanceEnabled (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel.setIsReady (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel.setVehicleCD (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel.ammunitionPanel (Runtime property descriptor)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel.lastSlotAction (Runtime property descriptor)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel.roleSkillSlot (Runtime property descriptor)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.AmmunitionPanelViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.RespawnAmmunitionPanelViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.RespawnAmmunitionPanelViewModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.RespawnAmmunitionPanelViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.RespawnAmmunitionPanelViewModel.getVehicleInfoType (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.RespawnAmmunitionPanelViewModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.RespawnAmmunitionPanelViewModel.vehicleInfo (Runtime property descriptor)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.RespawnAmmunitionPanelViewModel — INHERITS → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_panel_view_model.AmmunitionPanelViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.getFromWotPlus (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.getInventoryId (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.getIsElite (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.getIsPremium (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.getRentLeftBattles (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.getRentLeftTime (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.getRentLeftWins (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.getState (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.getTags (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.getVehicleId (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.getVehicleLongName (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.getVehicleLvl (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.getVehicleName (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.getVehicleNation (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.getVehicleRole (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.getVehicleShortName (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.getVehicleType (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.setFromWotPlus (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.setInventoryId (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.setIsElite (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.setIsPremium (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.setRentLeftBattles (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.setRentLeftTime (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.setRentLeftWins (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.setState (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.setTags (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.setVehicleId (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.setVehicleLongName (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.setVehicleLvl (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.setVehicleName (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.setVehicleNation (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.setVehicleRole (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.setVehicleShortName (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel.setVehicleType (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.respawn_ammunition_panel_view_model.VehicleInfoModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:10:58Z | runtime_introspection | Read-only REPL inventory: 57 symbols and 56 relationships.
