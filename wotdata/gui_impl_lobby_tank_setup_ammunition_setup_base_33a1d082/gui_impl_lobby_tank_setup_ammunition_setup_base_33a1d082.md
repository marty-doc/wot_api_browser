# gui.impl.lobby.tank_setup.ammunition_setup.base runtime API

- Module: gui.impl.lobby.tank_setup.ammunition_setup.base
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:23:24Z
- Symbols: 111
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.ammunition_setup.base

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "AmmunitionSetupViewModel", 
    "AsyncReturn", 
    "BackportContextMenuWindow", 
    "BackportTooltipWindow", 
    "BaseAmmunitionSetupView", 
    "CONTROLS", 
    "IItemsCache", 
    "ISettingsCore", 
    "R", 
    "TankSetupConstants", 
    "ViewImpl", 
    "ViewStatus", 
    "await_callback", 
    "dependency", 
    "playOptDeviceSlotEnter", 
    "setLastSlotAction", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel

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

### gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.ammunitionPanel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel"
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.getAmmunitionPanelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.getIsReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.getLastSlotActionType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.getOptionalDevicesAssistantType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.getRoleSkillSlotType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.getShow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.getTankSetupType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.getVehicleInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.lastSlotAction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel"
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.optionalDevicesAssistant

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel"
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.roleSkillSlot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel"
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.setIsReady

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.setShow

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.tankSetup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel"
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.vehicleInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel"
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.AsyncReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.BackportContextMenuWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BackportContextMenuWindow__appLoader", 
    "_BackportContextMenuWindow__contextMenuData", 
    "_BackportContextMenuWindow__contextMenuHideHandler", 
    "_finalize", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.BackportContextMenuWindow._BackportContextMenuWindow__contextMenuHideHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BackportContextMenuWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/backport/backport_context_menu.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.BackportContextMenuWindow._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BackportContextMenuWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/backport/backport_context_menu.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.BackportContextMenuWindow._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BackportContextMenuWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/backport/backport_context_menu.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.BackportTooltipWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "_BaseAmmunitionSetupView__onSettingsApplied", 
    "_BaseAmmunitionSetupView__settingsCore", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_ammunitionPanel", 
    "_createAmmunitionPanel", 
    "_createMainTankSetup", 
    "_createOptionalDevicesAssistantPanel", 
    "_createVehicleItem", 
    "_doChangeSetupLayoutIndex", 
    "_finalize", 
    "_getBackportContextMenuData", 
    "_getBackportTooltipData", 
    "_initialize", 
    "_itemsCache", 
    "_onChangeSetupIndex", 
    "_onClose", 
    "_onLoading", 
    "_onPanelSelected", 
    "_onPanelSlotClear", 
    "_onSlotAction", 
    "_onVehicleItemUpdated", 
    "_optionalDevicesAssistant", 
    "_recreateVehicleItem", 
    "_recreateVehicleSetups", 
    "_removeListeners", 
    "_removeOptionalDevicesAssistantPanel", 
    "_resetVehicleItem", 
    "_resetVehicleSetups", 
    "_tankSetup", 
    "_updateAmmunitionPanel", 
    "_vehItem", 
    "canQuit", 
    "createContextMenu", 
    "createToolTip", 
    "hasChanged", 
    "tankSetup", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._BaseAmmunitionSetupView__onSettingsApplied

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._createAmmunitionPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._createMainTankSetup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._createOptionalDevicesAssistantPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._createVehicleItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._doChangeSetupLayoutIndex

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._getBackportContextMenuData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._getBackportTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._onChangeSetupIndex

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._onLoading

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._onPanelSelected

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._onPanelSlotClear

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._onSlotAction

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._onVehicleItemUpdated

- Kind: method
- Signature: (self, sectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sectionName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._recreateVehicleItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._recreateVehicleSetups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._removeOptionalDevicesAssistantPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._resetVehicleItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._resetVehicleSetups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._updateAmmunitionPanel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "sectionName"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView.canQuit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView.hasChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView.tankSetup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView"
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView"
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.CONTROLS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BACK_DRAFT_INVERSION", 
    "KEYBOARD", 
    "KEYBOARD_IMPORTANT_BINDS", 
    "MOUSE_ARCADE_SENS", 
    "MOUSE_ASSIST_AIM_SENS", 
    "MOUSE_FREECAM_SENS", 
    "MOUSE_HORZ_INVERSION", 
    "MOUSE_SNIPER_SENS", 
    "MOUSE_STRATEGIC_SENS", 
    "MOUSE_VERT_INVERSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache"
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache"
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache"
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "restartApproved", 
      "force"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmators"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "names"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "overrideDict", 
      "disableStorages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/account_helpers/settings_core.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.TankSetupConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "APPLY_DEFAULT", 
    "APPLY_TYPE", 
    "APPLY_VEHICLE", 
    "BATTLE_ABILITIES", 
    "BATTLE_BOOSTERS", 
    "CONSUMABLES", 
    "CREW_BOOSTERS", 
    "EMPTY", 
    "EQUIP_COIN_INFO_TOOLTIP", 
    "OPT_DEVICES", 
    "SHELLS", 
    "SPECIAL_SETUP_INFO_SLOT_TOOLTIP", 
    "TAB_MODERNIZED", 
    "TAB_SIMPLE", 
    "TOGGLE_CAMOUFLAGE", 
    "TOGGLE_SHELLS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.TankSetupConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.TankSetupConstants", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/tank_setup_constants.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.ViewStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.await_callback

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "timeout"
    ], 
    "code_flags": 24579, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.playOptDeviceSlotEnter

- Kind: function
- Signature: (vehicle, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicle", 
      "slotID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/tank_setup_sounds.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.setLastSlotAction

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "viewModel", 
      "vehicle", 
      "setupName", 
      "actionType", 
      "intCD", 
      "slotID", 
      "leftID", 
      "rightID", 
      "leftIntCD", 
      "rightIntCD"
    ], 
    "code_flags": 67, 
    "defaults": [
      "-1", 
      "-1", 
      "-1", 
      "-1", 
      "-1", 
      "-1"
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/tank_setup_helper.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base.wg_await

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "future", 
      "timeout"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 81, 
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

- gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.getAmmunitionPanelType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.getIsReady (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.getLastSlotActionType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.getOptionalDevicesAssistantType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.getRoleSkillSlotType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.getShow (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.getTankSetupType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.getVehicleInfoType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.setIsReady (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.setShow (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.ammunitionPanel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.lastSlotAction (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.optionalDevicesAssistant (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.roleSkillSlot (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.tankSetup (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel.vehicleInfo (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base.AmmunitionSetupViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BackportContextMenuWindow — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.BackportContextMenuWindow._BackportContextMenuWindow__contextMenuHideHandler (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BackportContextMenuWindow — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.BackportContextMenuWindow._finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BackportContextMenuWindow — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.BackportContextMenuWindow._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BackportContextMenuWindow — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BackportTooltipWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._BaseAmmunitionSetupView__onSettingsApplied (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._createAmmunitionPanel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._createMainTankSetup (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._createOptionalDevicesAssistantPanel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._createVehicleItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._doChangeSetupLayoutIndex (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._getBackportContextMenuData (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._getBackportTooltipData (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._onChangeSetupIndex (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._onClose (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._onPanelSelected (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._onPanelSlotClear (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._onSlotAction (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._onVehicleItemUpdated (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._recreateVehicleItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._recreateVehicleSetups (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._removeOptionalDevicesAssistantPanel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._resetVehicleItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._resetVehicleSetups (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView._updateAmmunitionPanel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView.canQuit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView.hasChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView.tankSetup (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView.viewModel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base.CONTROLS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.applySetting (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.applySettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.clear (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.fini (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.getSetting (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.init (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.packSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.isReady (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.options (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore.storages (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base.TankSetupConstants — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.TankSetupConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.TankSetupConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base.ViewStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:23:24Z | runtime_introspection | Read-only REPL inventory: 111 symbols and 108 relationships.
