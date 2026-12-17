# gui.impl.lobby.tank_setup.ammunition_setup.base_hangar runtime API

- Module: gui.impl.lobby.tank_setup.ammunition_setup.base_hangar
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:23:25Z
- Symbols: 205
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "ActionsFactory", 
    "AmmunitionSetupViewEvent", 
    "AmmunitionSetupViewModel", 
    "AsyncReturn", 
    "BaseAmmunitionSetupView", 
    "BaseHangarAmmunitionSetupView", 
    "BaseSetupModel", 
    "CachedBlur", 
    "CameraRelatedEvents", 
    "CloseConfirmatorsHelper", 
    "EVENT_BUS_SCOPE", 
    "Event", 
    "ILobbyContext", 
    "InteractingItem", 
    "PopularLoadoutsTooltip", 
    "PrbActionEvent", 
    "R", 
    "SetupTabTooltipView", 
    "SoftException", 
    "TANK_SETUP_GROUPS", 
    "TOOLTIPS_CONSTANTS", 
    "TankSetupCloseConfirmatorsHelper", 
    "TankSetupConstants", 
    "TankSetupGroupsId", 
    "VIEW_ALIAS", 
    "ViewFlags", 
    "ViewSettings", 
    "WarningDescription", 
    "WarningTooltipView", 
    "adisp", 
    "createBackportTooltipContent", 
    "dependency", 
    "fillVehicleInfo", 
    "g_currentVehicle", 
    "g_eventBus", 
    "getContextMenuData", 
    "getShellsPriceDiscountTooltipData", 
    "getSlotSpecTooltipData", 
    "getSlotTooltipData", 
    "playEnterTankSetupView", 
    "playExitTankSetupView", 
    "prbDispatcherProperty", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CLOSE_VIEW", 
    "GF_RESIZED", 
    "HINT_ZONE_ADD", 
    "HINT_ZONE_CLICK", 
    "HINT_ZONE_HIDE", 
    "UPDATE_TTC"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel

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

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel.ammunitionPanel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel"
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel.getAmmunitionPanelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel.getIsReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel.getLastSlotActionType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel.getOptionalDevicesAssistantType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel.getRoleSkillSlotType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel.getShow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel.getTankSetupType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel.getVehicleInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel.lastSlotAction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel"
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel.optionalDevicesAssistant

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel"
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel.roleSkillSlot

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel"
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel.setIsReady

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel.setShow

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel.tankSetup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel"
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel.vehicleInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel"
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AsyncReturn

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

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView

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

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._BaseAmmunitionSetupView__onSettingsApplied

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._createAmmunitionPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._createMainTankSetup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._createOptionalDevicesAssistantPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._createVehicleItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._doChangeSetupLayoutIndex

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._getBackportContextMenuData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._getBackportTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._onChangeSetupIndex

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._onLoading

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._onPanelSelected

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._onPanelSlotClear

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._onSlotAction

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._onVehicleItemUpdated

- Kind: method
- Signature: (self, sectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._recreateVehicleItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._recreateVehicleSetups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._removeOptionalDevicesAssistantPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._resetVehicleItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._resetVehicleSetups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._updateAmmunitionPanel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView.canQuit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView.hasChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView.tankSetup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView"
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView"
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "_BaseHangarAmmunitionSetupView__blur", 
    "_BaseHangarAmmunitionSetupView__closeConfirmatorHelper", 
    "_BaseHangarAmmunitionSetupView__createCopyVehicle", 
    "_BaseHangarAmmunitionSetupView__moneyCache", 
    "_BaseHangarAmmunitionSetupView__onAnimationEnd", 
    "_BaseHangarAmmunitionSetupView__onCloseView", 
    "_BaseHangarAmmunitionSetupView__onDragDropSwap", 
    "_BaseHangarAmmunitionSetupView__onResized", 
    "_BaseHangarAmmunitionSetupView__onSpecializationSelect", 
    "_BaseHangarAmmunitionSetupView__onViewRendered", 
    "_BaseHangarAmmunitionSetupView__updateTTC", 
    "_VIEW_FLAG", 
    "_VIEW_MODEL", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_closeConfirmator", 
    "_closeWindow", 
    "_createAmmunitionPanel", 
    "_createBlur", 
    "_createMainTankSetup", 
    "_createVehicleItem", 
    "_finalize", 
    "_getBackportContextMenuData", 
    "_getBackportTooltipData", 
    "_getEquipmentsPairs", 
    "_initialize", 
    "_isClosed", 
    "_lobbyContext", 
    "_onAcceptComplete", 
    "_onClose", 
    "_onLoading", 
    "_onSyncCompleted", 
    "_previousSectionName", 
    "_recreateVehicleItem", 
    "_recreateVehicleSetups", 
    "_removeListeners", 
    "_updateAmmunitionPanel", 
    "createToolTipContent", 
    "getSelectedSetup", 
    "getVehicleItem", 
    "onAnimationEnd", 
    "onClose", 
    "prbDispatcher", 
    "sendSlotAction", 
    "setLastSlotAction"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._BaseHangarAmmunitionSetupView__createCopyVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._BaseHangarAmmunitionSetupView__onAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._BaseHangarAmmunitionSetupView__onCloseView

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._BaseHangarAmmunitionSetupView__onDragDropSwap

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._BaseHangarAmmunitionSetupView__onResized

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._BaseHangarAmmunitionSetupView__onSpecializationSelect

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._BaseHangarAmmunitionSetupView__onViewRendered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._BaseHangarAmmunitionSetupView__updateTTC

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView", 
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
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._closeConfirmator

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._closeWindow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._createAmmunitionPanel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._createBlur

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._createMainTankSetup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._createVehicleItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._getBackportContextMenuData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._getBackportTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._getEquipmentsPairs

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._onAcceptComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._onClose

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._onLoading

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._onSyncCompleted

- Kind: method
- Signature: (self, _, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 342, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._recreateVehicleItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._recreateVehicleSetups

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._updateAmmunitionPanel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView", 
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
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView.getSelectedSetup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView.getVehicleItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView"
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView.sendSlotAction

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView.setLastSlotAction

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "ADD_ONE_SLOT_ACTION", 
    "DECONSTRUCT_SLOT_ACTION", 
    "DEMOUNT_SLOT_ACTION", 
    "DEMOUNT_SLOT_FROM_SETUPS_ACTION", 
    "DEMOUNT_SLOT_FROM_SETUP_ACTION", 
    "DESTROY_SLOT_ACTION", 
    "DRAG_AND_DROP_SLOT_ACTION", 
    "RETURN_TO_STORAGE_ACTION", 
    "REVERT_SLOT_ACTION", 
    "SELECT_SLOT_ACTION", 
    "SHOW_INFO_SLOT_ACTION", 
    "SWAP_SLOTS_ACTION", 
    "UPGRADE_SLOT_ACTION", 
    "_initialize", 
    "dealPanel", 
    "filter", 
    "getDealPanelType", 
    "getFilterType", 
    "getSlots", 
    "getSlotsType", 
    "getSyncInitiator", 
    "getTabsType", 
    "onAutoRenewalChanged", 
    "onDealCancelled", 
    "onDealConfirmed", 
    "onFilterChanged", 
    "onFilterReset", 
    "onSlotAction", 
    "onTabChanged", 
    "setSlots", 
    "setSyncInitiator", 
    "tabs"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_setup_model.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel.dealPanel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel.filter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel.getDealPanelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_setup_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel.getFilterType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_setup_model.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel.getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_setup_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel.getSlotsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_setup_model.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel.getSyncInitiator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_setup_model.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel.getTabsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_setup_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel.setSlots

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_setup_model.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel.setSyncInitiator

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/sub_views/base_setup_model.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel.tabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel"
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CachedBlur

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_CachedBlur__updateRects", 
    "addRect", 
    "changeRect", 
    "config", 
    "disable", 
    "enable", 
    "enabled", 
    "fini", 
    "removeRect"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CachedBlur._CachedBlur__updateRects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CachedBlur", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CachedBlur.addRect

- Kind: method
- Signature: (self, blurRect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CachedBlur", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "blurRect"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CachedBlur.changeRect

- Kind: method
- Signature: (self, rectId, blurRect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CachedBlur", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rectId", 
      "blurRect"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CachedBlur.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CachedBlur"
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CachedBlur.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CachedBlur", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CachedBlur.enable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CachedBlur", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CachedBlur.enabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CachedBlur"
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CachedBlur.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CachedBlur", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 427, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CachedBlur.removeRect

- Kind: method
- Signature: (self, rectId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CachedBlur", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rectId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/view_helpers/blur_manager.py", 
    "first_line": 450, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CameraRelatedEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CAMERA_ENTITY_UPDATED", 
    "FORCE_DISABLE_CAMERA_MOVEMENT", 
    "FORCE_DISABLE_IDLE_PARALAX_MOVEMENT", 
    "IDLE_CAMERA", 
    "LOBBY_VIEW_MOUSE_MOVE", 
    "ON_RESIZE", 
    "VEHICLE_LOADING"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CloseConfirmatorsHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_CloseConfirmatorsHelper__closeConfirmator", 
    "_CloseConfirmatorsHelper__confirmEvent", 
    "_CloseConfirmatorsHelper__confirmHeaderNavigation", 
    "_CloseConfirmatorsHelper__confirmPlatoonCreation", 
    "_addPlatoonCreationConfirmator", 
    "_deletePlatoonCreationConfirmator", 
    "_lobbyContext", 
    "getRestrictedEvents", 
    "getRestrictedGuiImplViews", 
    "getRestrictedSfViews", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CloseConfirmatorsHelper._CloseConfirmatorsHelper__confirmEvent

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CloseConfirmatorsHelper", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CloseConfirmatorsHelper._CloseConfirmatorsHelper__confirmHeaderNavigation

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CloseConfirmatorsHelper", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CloseConfirmatorsHelper._CloseConfirmatorsHelper__confirmPlatoonCreation

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CloseConfirmatorsHelper", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CloseConfirmatorsHelper._addPlatoonCreationConfirmator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CloseConfirmatorsHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/close_confiramtor_helper.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CloseConfirmatorsHelper._deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CloseConfirmatorsHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/close_confiramtor_helper.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CloseConfirmatorsHelper.getRestrictedEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CloseConfirmatorsHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/close_confiramtor_helper.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CloseConfirmatorsHelper.getRestrictedGuiImplViews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CloseConfirmatorsHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/close_confiramtor_helper.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CloseConfirmatorsHelper.getRestrictedSfViews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CloseConfirmatorsHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/close_confiramtor_helper.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CloseConfirmatorsHelper.start

- Kind: method
- Signature: (self, closeConfirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CloseConfirmatorsHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "closeConfirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/close_confiramtor_helper.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CloseConfirmatorsHelper.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CloseConfirmatorsHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/close_confiramtor_helper.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext"
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext"
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.InteractingItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_InteractingItem__item", 
    "_itemsCache", 
    "clear", 
    "getItem", 
    "onAcceptComplete", 
    "onItemUpdated", 
    "onRevert", 
    "onSlotAction", 
    "setItem"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.InteractingItem.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.InteractingItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/base.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.InteractingItem.getItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.InteractingItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/base.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.InteractingItem.setItem

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.InteractingItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/interactors/base.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.PopularLoadoutsTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_PopularLoadoutsTooltip__itemsCache", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "_optionalDevicesResultType", 
    "_vehCompDescr", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.PopularLoadoutsTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.PopularLoadoutsTooltip", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tanksetup/tooltips/popular_loadouts_tooltip.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.PopularLoadoutsTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.PopularLoadoutsTooltip"
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.PrbActionEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "LEAVE", 
    "SELECT"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.SetupTabTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.SetupTabTooltipView._onLoading

- Kind: method
- Signature: (self, name, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.SetupTabTooltipView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/tooltips/setup_tab_tooltip_view.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.SetupTabTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.SetupTabTooltipView"
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.TOOLTIPS_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 415, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUS

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.TankSetupCloseConfirmatorsHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getRestrictedEvents", 
    "getRestrictedSfViews"
  ], 
  "bases": [
    "gui.shared.close_confiramtor_helper.CloseConfirmatorsHelper"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.TankSetupCloseConfirmatorsHelper.getRestrictedEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.TankSetupCloseConfirmatorsHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.TankSetupCloseConfirmatorsHelper.getRestrictedSfViews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.TankSetupCloseConfirmatorsHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/ammunition_setup/base_hangar.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.TankSetupConstants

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

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.TankSetupConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.TankSetupConstants", 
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

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.TankSetupGroupsId

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "EQUIPMENT_AND_SHELLS", 
    "OPTIONAL_DEVICES_AND_BOOSTERS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 232, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ViewFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/gui_constants.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ViewSettings"
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ViewSettings"
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ViewSettings"
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ViewSettings"
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ViewSettings"
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.WarningDescription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "SIMILARDEVICEALREADYINSTALLED", 
    "USELESSBATTLEBOOSTER", 
    "USELESSCREWSKILLBATTLEBOOSTER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.WarningTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.WarningTooltipView._onLoading

- Kind: method
- Signature: (self, reason, isCritical, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.WarningTooltipView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "isCritical"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/tooltips/warning_tooltip_view.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.WarningTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.WarningTooltipView"
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.createBackportTooltipContent

- Kind: function
- Signature: (specialAlias=, specialArgs=, isSpecial=True, tooltip=, tooltipData=, isWulfTooltip=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "specialAlias", 
      "specialArgs", 
      "isSpecial", 
      "tooltip", 
      "tooltipData", 
      "isWulfTooltip"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "True", 
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/backport/backport_tooltip.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.fillVehicleInfo

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "vehInfo", 
      "vehicle", 
      "separateIGRTag", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/auxiliary/vehicle_helper.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.getContextMenuData

- Kind: function
- Signature: (event, uniqueID, selectedSetup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "event", 
      "uniqueID", 
      "selectedSetup"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/backports/context_menu.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.getShellsPriceDiscountTooltipData

- Kind: function
- Signature: (event, tooltipId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "event", 
      "tooltipId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/backports/tooltips.py", 
    "first_line": 312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.getSlotSpecTooltipData

- Kind: function
- Signature: (event, tooltipId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "event", 
      "tooltipId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/backports/tooltips.py", 
    "first_line": 301, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.getSlotTooltipData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "event", 
      "vehicle", 
      "currentSlotID", 
      "currentSection", 
      "tooltipsMap"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/backports/tooltips.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.playEnterTankSetupView

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/tank_setup_sounds.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.playExitTankSetupView

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/tank_setup_sounds.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.prbDispatcherProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.wg_async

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

### gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.wg_await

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

- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel.getAmmunitionPanelType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel.getIsReady (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel.getLastSlotActionType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel.getOptionalDevicesAssistantType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel.getRoleSkillSlotType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel.getShow (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel.getTankSetupType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel.getVehicleInfoType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel.setIsReady (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel.setShow (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel.ammunitionPanel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel.lastSlotAction (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel.optionalDevicesAssistant (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel.roleSkillSlot (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel.tankSetup (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel.vehicleInfo (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AmmunitionSetupViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._BaseAmmunitionSetupView__onSettingsApplied (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._createAmmunitionPanel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._createMainTankSetup (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._createOptionalDevicesAssistantPanel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._createVehicleItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._doChangeSetupLayoutIndex (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._getBackportContextMenuData (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._getBackportTooltipData (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._onChangeSetupIndex (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._onClose (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._onPanelSelected (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._onPanelSlotClear (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._onSlotAction (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._onVehicleItemUpdated (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._recreateVehicleItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._recreateVehicleSetups (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._removeOptionalDevicesAssistantPanel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._resetVehicleItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._resetVehicleSetups (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView._updateAmmunitionPanel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView.canQuit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView.hasChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView.tankSetup (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView.viewModel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseAmmunitionSetupView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._BaseHangarAmmunitionSetupView__createCopyVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._BaseHangarAmmunitionSetupView__onAnimationEnd (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._BaseHangarAmmunitionSetupView__onCloseView (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._BaseHangarAmmunitionSetupView__onDragDropSwap (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._BaseHangarAmmunitionSetupView__onResized (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._BaseHangarAmmunitionSetupView__onSpecializationSelect (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._BaseHangarAmmunitionSetupView__onViewRendered (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._BaseHangarAmmunitionSetupView__updateTTC (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._closeConfirmator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._closeWindow (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._createAmmunitionPanel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._createBlur (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._createMainTankSetup (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._createVehicleItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._getBackportContextMenuData (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._getBackportTooltipData (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._getEquipmentsPairs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._onAcceptComplete (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._onClose (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._onSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._recreateVehicleItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._recreateVehicleSetups (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView._updateAmmunitionPanel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView.getSelectedSetup (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView.getVehicleItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView.sendSlotAction (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView.setLastSlotAction (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView.prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseHangarAmmunitionSetupView — INHERITS → gui.impl.lobby.tank_setup.ammunition_setup.base.BaseAmmunitionSetupView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel.getDealPanelType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel.getFilterType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel.getSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel.getSlotsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel.getSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel.getTabsType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel.setSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel.setSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel.dealPanel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel.filter (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel.tabs (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.BaseSetupModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CachedBlur — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CachedBlur._CachedBlur__updateRects (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CachedBlur — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CachedBlur.addRect (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CachedBlur — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CachedBlur.changeRect (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CachedBlur — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CachedBlur.disable (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CachedBlur — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CachedBlur.enable (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CachedBlur — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CachedBlur.fini (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CachedBlur — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CachedBlur.removeRect (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CachedBlur — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CachedBlur.config (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CachedBlur — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CachedBlur.enabled (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CachedBlur — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CameraRelatedEvents — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CloseConfirmatorsHelper — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CloseConfirmatorsHelper._CloseConfirmatorsHelper__confirmEvent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CloseConfirmatorsHelper — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CloseConfirmatorsHelper._CloseConfirmatorsHelper__confirmHeaderNavigation (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CloseConfirmatorsHelper — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CloseConfirmatorsHelper._CloseConfirmatorsHelper__confirmPlatoonCreation (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CloseConfirmatorsHelper — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CloseConfirmatorsHelper._addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CloseConfirmatorsHelper — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CloseConfirmatorsHelper._deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CloseConfirmatorsHelper — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CloseConfirmatorsHelper.getRestrictedEvents (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CloseConfirmatorsHelper — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CloseConfirmatorsHelper.getRestrictedGuiImplViews (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CloseConfirmatorsHelper — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CloseConfirmatorsHelper.getRestrictedSfViews (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CloseConfirmatorsHelper — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CloseConfirmatorsHelper.start (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CloseConfirmatorsHelper — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CloseConfirmatorsHelper.stop (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.CloseConfirmatorsHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.Event — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.Event.clear (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.InteractingItem — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.InteractingItem.clear (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.InteractingItem — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.InteractingItem.getItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.InteractingItem — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.InteractingItem.setItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.InteractingItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.PopularLoadoutsTooltip — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.PopularLoadoutsTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.PopularLoadoutsTooltip — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.PopularLoadoutsTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.PopularLoadoutsTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.PrbActionEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.SetupTabTooltipView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.SetupTabTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.SetupTabTooltipView — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.SetupTabTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.SetupTabTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.TankSetupCloseConfirmatorsHelper — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.TankSetupCloseConfirmatorsHelper.getRestrictedEvents (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.TankSetupCloseConfirmatorsHelper — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.TankSetupCloseConfirmatorsHelper.getRestrictedSfViews (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.TankSetupCloseConfirmatorsHelper — INHERITS → gui.shared.close_confiramtor_helper.CloseConfirmatorsHelper (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.TankSetupConstants — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.TankSetupConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.TankSetupConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.TankSetupGroupsId — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ViewFlags — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ViewSettings — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.WarningDescription — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.WarningTooltipView — DECLARES_METHOD → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.WarningTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.WarningTooltipView — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.WarningTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.WarningTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar.prbDispatcherProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar — IMPORTS → adisp (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar — IMPORTS → gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.ammunition_setup.base_hangar — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:23:25Z | runtime_introspection | Read-only REPL inventory: 205 symbols and 197 relationships.
