# gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model runtime API

- Module: gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:16:12Z
- Symbols: 155
- Resources: 0

## Runtime symbols

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AmmunitionPanelModel", 
    "AmmunitionSetupViewModel", 
    "MainTankSetupModel", 
    "OptionalDevicesAssistantModel", 
    "RoleSkillSlotModel", 
    "TankSetupActionModel", 
    "VehicleInfoModel", 
    "ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_initialize", 
    "getAmmoNotFull", 
    "getIsSetupSwitchInProgress", 
    "getSectionGroups", 
    "getSectionGroupsType", 
    "getSelectedSection", 
    "getSelectedSlot", 
    "getSyncInitiator", 
    "onChangeSetupIndex", 
    "onDragDropSwap", 
    "onSectionResized", 
    "onSectionSelect", 
    "onSlotClear", 
    "onSpecializationSelect", 
    "setAmmoNotFull", 
    "setIsSetupSwitchInProgress", 
    "setSectionGroups", 
    "setSelectedSection", 
    "setSelectedSlot", 
    "setSyncInitiator"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_panel_model.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel.getAmmoNotFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_panel_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel.getIsSetupSwitchInProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_panel_model.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel.getSectionGroups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_panel_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel.getSectionGroupsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_panel_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel.getSelectedSection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_panel_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel.getSelectedSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_panel_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel.getSyncInitiator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_panel_model.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel.setAmmoNotFull

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_panel_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel.setIsSetupSwitchInProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_panel_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel.setSectionGroups

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_panel_model.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel.setSelectedSection

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_panel_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel.setSelectedSlot

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_panel_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel.setSyncInitiator

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/ammunition_panel_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "ammunitionPanel", 
    "getAmmunitionPanelType", 
    "getIsReady", 
    "getLastSlotActionType", 
    "getOptionalDevicesAssistantType", 
    "getRoleSkillSlotType", 
    "getShow", 
    "getTankSetupType", 
    "getVehicleInfoType", 
    "lastSlotAction", 
    "onAnimationEnd", 
    "onClose", 
    "onResized", 
    "onViewRendered", 
    "optionalDevicesAssistant", 
    "roleSkillSlot", 
    "setIsReady", 
    "setShow", 
    "tankSetup", 
    "vehicleInfo"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/ammunition_setup_view_model.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel.ammunitionPanel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel"
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel.getAmmunitionPanelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/ammunition_setup_view_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel.getIsReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/ammunition_setup_view_model.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel.getLastSlotActionType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/ammunition_setup_view_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel.getOptionalDevicesAssistantType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/ammunition_setup_view_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel.getRoleSkillSlotType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/ammunition_setup_view_model.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel.getShow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/ammunition_setup_view_model.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel.getTankSetupType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/ammunition_setup_view_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel.getVehicleInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/ammunition_setup_view_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel.lastSlotAction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel"
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel.optionalDevicesAssistant

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel"
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel.roleSkillSlot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel"
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel.setIsReady

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/ammunition_setup_view_model.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel.setShow

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/ammunition_setup_view_model.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel.tankSetup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel"
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel.vehicleInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel"
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.MainTankSetupModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "battleBoostersSetup", 
    "consumablesSetup", 
    "getBattleBoostersSetupType", 
    "getConsumablesSetupType", 
    "getOptDevicesSetupType", 
    "getSelectedSetup", 
    "getShellsSetupType", 
    "optDevicesSetup", 
    "setSelectedSetup", 
    "shellsSetup"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.MainTankSetupModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.MainTankSetupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/main_tank_setup_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.MainTankSetupModel.battleBoostersSetup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.MainTankSetupModel"
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.MainTankSetupModel.consumablesSetup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.MainTankSetupModel"
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.MainTankSetupModel.getBattleBoostersSetupType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.MainTankSetupModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/main_tank_setup_model.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.MainTankSetupModel.getConsumablesSetupType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.MainTankSetupModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/main_tank_setup_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.MainTankSetupModel.getOptDevicesSetupType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.MainTankSetupModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/main_tank_setup_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.MainTankSetupModel.getSelectedSetup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.MainTankSetupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/main_tank_setup_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.MainTankSetupModel.getShellsSetupType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.MainTankSetupModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/main_tank_setup_model.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.MainTankSetupModel.optDevicesSetup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.MainTankSetupModel"
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.MainTankSetupModel.setSelectedSetup

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.MainTankSetupModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/main_tank_setup_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.MainTankSetupModel.shellsSetup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.MainTankSetupModel"
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.OptionalDevicesAssistantModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getOptionalDevicesAssistantPresets", 
    "getOptionalDevicesAssistantPresetsType", 
    "getSelectedPresetType", 
    "getState", 
    "onPresetSelected", 
    "selectedPreset", 
    "setOptionalDevicesAssistantPresets", 
    "setState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.OptionalDevicesAssistantModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.OptionalDevicesAssistantModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/optional_devices_assistant_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.OptionalDevicesAssistantModel.getOptionalDevicesAssistantPresets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.OptionalDevicesAssistantModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/optional_devices_assistant_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.OptionalDevicesAssistantModel.getOptionalDevicesAssistantPresetsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.OptionalDevicesAssistantModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/optional_devices_assistant_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.OptionalDevicesAssistantModel.getSelectedPresetType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.OptionalDevicesAssistantModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/optional_devices_assistant_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.OptionalDevicesAssistantModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.OptionalDevicesAssistantModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/optional_devices_assistant_model.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.OptionalDevicesAssistantModel.selectedPreset

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.OptionalDevicesAssistantModel"
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.OptionalDevicesAssistantModel.setOptionalDevicesAssistantPresets

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.OptionalDevicesAssistantModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/optional_devices_assistant_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.OptionalDevicesAssistantModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.OptionalDevicesAssistantModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/optional_devices_assistant_model.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.RoleSkillSlotModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getRoleSkill", 
    "getTooltipBody", 
    "getTooltipHeader", 
    "getTooltipId", 
    "setRoleSkill", 
    "setTooltipBody", 
    "setTooltipHeader", 
    "setTooltipId"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.RoleSkillSlotModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.RoleSkillSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/role_skill_slot_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.RoleSkillSlotModel.getRoleSkill

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.RoleSkillSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/role_skill_slot_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.RoleSkillSlotModel.getTooltipBody

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.RoleSkillSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/role_skill_slot_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.RoleSkillSlotModel.getTooltipHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.RoleSkillSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/role_skill_slot_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.RoleSkillSlotModel.getTooltipId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.RoleSkillSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/role_skill_slot_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.RoleSkillSlotModel.setRoleSkill

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.RoleSkillSlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/role_skill_slot_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.RoleSkillSlotModel.setTooltipBody

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.RoleSkillSlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/role_skill_slot_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.RoleSkillSlotModel.setTooltipHeader

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.RoleSkillSlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/role_skill_slot_model.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.RoleSkillSlotModel.setTooltipId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.RoleSkillSlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/common/role_skill_slot_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getActionType", 
    "getInstalledSlotId", 
    "getIntCD", 
    "getLeftID", 
    "getLeftIntCD", 
    "getRightID", 
    "getRightIntCD", 
    "setActionType", 
    "setInstalledSlotId", 
    "setIntCD", 
    "setLeftID", 
    "setLeftIntCD", 
    "setRightID", 
    "setRightIntCD"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/tank_setup_action_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel.getActionType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/tank_setup_action_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel.getInstalledSlotId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/tank_setup_action_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel.getIntCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/tank_setup_action_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel.getLeftID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/tank_setup_action_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel.getLeftIntCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/tank_setup_action_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel.getRightID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/tank_setup_action_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel.getRightIntCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/tank_setup_action_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel.setActionType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/tank_setup_action_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel.setInstalledSlotId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/tank_setup_action_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel.setIntCD

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/tank_setup_action_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel.setLeftID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/tank_setup_action_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel.setLeftIntCD

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/tank_setup_action_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel.setRightID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/tank_setup_action_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel.setRightIntCD

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/tank_setup_action_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel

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

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.getFromWotPlus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.getInventoryId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.getIsElite

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.getIsPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.getRentLeftBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.getRentLeftTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.getRentLeftWins

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.getTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.getVehicleId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.getVehicleLongName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.getVehicleLvl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.getVehicleName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.getVehicleNation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.getVehicleRole

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.getVehicleShortName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.getVehicleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.setFromWotPlus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.setInventoryId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.setIsElite

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.setIsPremium

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.setRentLeftBattles

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.setRentLeftTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.setRentLeftWins

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.setTags

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.setVehicleId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.setVehicleLongName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.setVehicleLvl

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.setVehicleName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.setVehicleNation

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.setVehicleRole

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.setVehicleShortName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.setVehicleType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel", 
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

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "_addArrayProperty", 
    "_addBoolProperty", 
    "_addCommand", 
    "_addMapProperty", 
    "_addNumberProperty", 
    "_addProperty", 
    "_addPropertyAsPyObjectEntity", 
    "_addRealProperty", 
    "_addResourceProperty", 
    "_addStringProperty", 
    "_addViewModelProperty", 
    "_addViewProperty", 
    "_getArray", 
    "_getBool", 
    "_getMap", 
    "_getNumber", 
    "_getReal", 
    "_getResource", 
    "_getString", 
    "_getValue", 
    "_getView", 
    "_getViewModel", 
    "_initialize", 
    "_setArray", 
    "_setBool", 
    "_setMap", 
    "_setNumber", 
    "_setReal", 
    "_setResource", 
    "_setString", 
    "_setValue", 
    "_setView", 
    "_setViewModel", 
    "commit", 
    "hold", 
    "proxy", 
    "rollback", 
    "transaction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._addArrayProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._addBoolProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._addCommand

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._addMapProperty

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._addNumberProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 317, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._addProperty

- Kind: method
- Signature: (self, name, propertyType, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "propertyType", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._addPropertyAsPyObjectEntity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "propertyType", 
      "pyValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._addRealProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0.0"
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._addResourceProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._addStringProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._addViewModelProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 349, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._addViewProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._getArray

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._getBool

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._getMap

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._getNumber

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._getReal

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._getResource

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._getString

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._getValue

- Kind: method
- Signature: (self, index, propertyType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "propertyType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._getView

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._getViewModel

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "index"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 267, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._setValue

- Kind: method
- Signature: (self, index, propertyType, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "index", 
      "propertyType", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._setView

- Kind: method
- Signature: (self, index, pyValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "pyValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "index", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel.commit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel.hold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel.rollback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view_model.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 31, 
    "defaults": [], 
    "filename": "scripts/common/Lib/contextlib.py", 
    "first_line": 82, 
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

- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel.getAmmoNotFull (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel.getIsSetupSwitchInProgress (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel.getSectionGroups (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel.getSectionGroupsType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel.getSelectedSection (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel.getSelectedSlot (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel.getSyncInitiator (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel.setAmmoNotFull (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel.setIsSetupSwitchInProgress (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel.setSectionGroups (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel.setSelectedSection (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel.setSelectedSlot (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel.setSyncInitiator (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionPanelModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel.getAmmunitionPanelType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel.getIsReady (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel.getLastSlotActionType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel.getOptionalDevicesAssistantType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel.getRoleSkillSlotType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel.getShow (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel.getTankSetupType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel.getVehicleInfoType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel.setIsReady (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel.setShow (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel.ammunitionPanel (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel.lastSlotAction (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel.optionalDevicesAssistant (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel.roleSkillSlot (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel.tankSetup (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel.vehicleInfo (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.AmmunitionSetupViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.MainTankSetupModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.MainTankSetupModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.MainTankSetupModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.MainTankSetupModel.getBattleBoostersSetupType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.MainTankSetupModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.MainTankSetupModel.getConsumablesSetupType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.MainTankSetupModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.MainTankSetupModel.getOptDevicesSetupType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.MainTankSetupModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.MainTankSetupModel.getSelectedSetup (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.MainTankSetupModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.MainTankSetupModel.getShellsSetupType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.MainTankSetupModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.MainTankSetupModel.setSelectedSetup (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.MainTankSetupModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.MainTankSetupModel.battleBoostersSetup (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.MainTankSetupModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.MainTankSetupModel.consumablesSetup (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.MainTankSetupModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.MainTankSetupModel.optDevicesSetup (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.MainTankSetupModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.MainTankSetupModel.shellsSetup (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.MainTankSetupModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.OptionalDevicesAssistantModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.OptionalDevicesAssistantModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.OptionalDevicesAssistantModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.OptionalDevicesAssistantModel.getOptionalDevicesAssistantPresets (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.OptionalDevicesAssistantModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.OptionalDevicesAssistantModel.getOptionalDevicesAssistantPresetsType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.OptionalDevicesAssistantModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.OptionalDevicesAssistantModel.getSelectedPresetType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.OptionalDevicesAssistantModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.OptionalDevicesAssistantModel.getState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.OptionalDevicesAssistantModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.OptionalDevicesAssistantModel.setOptionalDevicesAssistantPresets (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.OptionalDevicesAssistantModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.OptionalDevicesAssistantModel.setState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.OptionalDevicesAssistantModel — DECLARES_PROPERTY → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.OptionalDevicesAssistantModel.selectedPreset (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.OptionalDevicesAssistantModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.RoleSkillSlotModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.RoleSkillSlotModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.RoleSkillSlotModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.RoleSkillSlotModel.getRoleSkill (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.RoleSkillSlotModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.RoleSkillSlotModel.getTooltipBody (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.RoleSkillSlotModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.RoleSkillSlotModel.getTooltipHeader (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.RoleSkillSlotModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.RoleSkillSlotModel.getTooltipId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.RoleSkillSlotModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.RoleSkillSlotModel.setRoleSkill (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.RoleSkillSlotModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.RoleSkillSlotModel.setTooltipBody (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.RoleSkillSlotModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.RoleSkillSlotModel.setTooltipHeader (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.RoleSkillSlotModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.RoleSkillSlotModel.setTooltipId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.RoleSkillSlotModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel.getActionType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel.getInstalledSlotId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel.getIntCD (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel.getLeftID (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel.getLeftIntCD (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel.getRightID (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel.getRightIntCD (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel.setActionType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel.setInstalledSlotId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel.setIntCD (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel.setLeftID (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel.setLeftIntCD (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel.setRightID (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel.setRightIntCD (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.TankSetupActionModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.getFromWotPlus (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.getInventoryId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.getIsElite (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.getIsPremium (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.getRentLeftBattles (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.getRentLeftTime (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.getRentLeftWins (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.getState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.getTags (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.getVehicleId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.getVehicleLongName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.getVehicleLvl (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.getVehicleName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.getVehicleNation (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.getVehicleRole (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.getVehicleShortName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.getVehicleType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.setFromWotPlus (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.setInventoryId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.setIsElite (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.setIsPremium (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.setRentLeftBattles (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.setRentLeftTime (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.setRentLeftWins (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.setState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.setTags (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.setVehicleId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.setVehicleLongName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.setVehicleLvl (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.setVehicleName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.setVehicleNation (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.setVehicleRole (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.setVehicleShortName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel.setVehicleType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.VehicleInfoModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._addArrayProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._addBoolProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._addCommand (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._addMapProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._addNumberProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._addProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._addRealProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._addResourceProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._addStringProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._addViewModelProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._addViewProperty (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._getArray (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._getBool (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._getMap (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._getNumber (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._getReal (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._getResource (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._getString (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._getValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._getView (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._getViewModel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._setArray (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._setBool (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._setMap (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._setNumber (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._setReal (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._setResource (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._setString (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._setValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._setView (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel._setViewModel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel.commit (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel.hold (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel.rollback (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel — DECLARES_METHOD → gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel.transaction (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.tank_setup.ammunition_setup_view_model.ViewModel — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:16:12Z | runtime_introspection | Read-only REPL inventory: 155 symbols and 154 relationships.
