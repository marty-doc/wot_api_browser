# gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster runtime API

- Module: gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:35:26Z
- Symbols: 71
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "ActionsFactory", 
    "BaseHangarEquipmentSlotContextMenu", 
    "BaseItemContextMenu", 
    "BaseSetupModel", 
    "BaseSlotContextMenu", 
    "BattleBoosterItemContextMenu", 
    "BattleBoosterSlotContextMenu", 
    "CMLabel", 
    "HangarBattleBoosterSlotContextMenu", 
    "SequenceIDGenerator", 
    "SoundGroups", 
    "TankSetupCMLabel", 
    "TankSetupConstants", 
    "TankSetupSoundEvents", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "option", 
    "shop"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_BaseHangarEquipmentSlotContextMenu__lobbyContext", 
    "_doPutOnAction", 
    "_getVehicle", 
    "_isVisible", 
    "_makePutOnAction", 
    "_postProcessLayoutAfterSwap", 
    "_putOnAction", 
    "_showInfo", 
    "_sqGen", 
    "_upgradeEquipment", 
    "putOnFirst", 
    "putOnSecond", 
    "putOnThird", 
    "showInfo", 
    "upgrade"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu._doPutOnAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu", 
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

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu._getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/base_equipment.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu._isVisible

- Kind: method
- Signature: (self, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "label"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/base_equipment.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu._makePutOnAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu", 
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

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu._postProcessLayoutAfterSwap

- Kind: method
- Signature: (self, layout)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "layout"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/base_equipment.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu._putOnAction

- Kind: method
- Signature: (self, onId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/base_equipment.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu._showInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/base_equipment.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu._upgradeEquipment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/base_equipment.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu.putOnFirst

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/cm_handlers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu.putOnSecond

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/cm_handlers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu.putOnThird

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/cm_handlers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu.showInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/cm_handlers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu.upgrade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/cm_handlers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseItemContextMenu

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getOptionCustomData", 
    "_initFlashValues", 
    "_isVisible", 
    "_sendPutOnSlotAction"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseItemContextMenu._getOptionCustomData

- Kind: method
- Signature: (self, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseItemContextMenu", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "label"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/base.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseItemContextMenu._initFlashValues

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseItemContextMenu", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/base.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseItemContextMenu._isVisible

- Kind: method
- Signature: (self, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseItemContextMenu", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "label"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/base.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseItemContextMenu._sendPutOnSlotAction

- Kind: method
- Signature: (self, onId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseItemContextMenu", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/base.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel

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

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel", 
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

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel.dealPanel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel.filter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel.getDealPanelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel", 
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

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel.getFilterType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel", 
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

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel.getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel", 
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

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel.getSlotsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel", 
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

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel.getSyncInitiator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel", 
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

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel.getTabsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel", 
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

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel.setSlots

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel", 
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

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel.setSyncInitiator

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel", 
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

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel.tabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSlotContextMenu

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_isItemInInventory", 
    "_isItemInOtherLayout", 
    "_isVisible", 
    "_sendPutOnSlotAction"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSlotContextMenu._isItemInInventory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSlotContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/base.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSlotContextMenu._isItemInOtherLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSlotContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/base.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSlotContextMenu._isVisible

- Kind: method
- Signature: (self, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSlotContextMenu", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "label"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/base.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSlotContextMenu._sendPutOnSlotAction

- Kind: method
- Signature: (self, onId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSlotContextMenu", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/base.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BattleBoosterItemContextMenu

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BattleBoosterItemContextMenu__sqGen", 
    "_getVehicleItems", 
    "_isVisible", 
    "buyMore", 
    "select"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BattleBoosterItemContextMenu._getVehicleItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BattleBoosterItemContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/battle_booster.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BattleBoosterItemContextMenu._isVisible

- Kind: method
- Signature: (self, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BattleBoosterItemContextMenu", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "label"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/battle_booster.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BattleBoosterItemContextMenu.buyMore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BattleBoosterItemContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/cm_handlers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BattleBoosterItemContextMenu.select

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BattleBoosterItemContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/cm_handlers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BattleBoosterSlotContextMenu

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_BattleBoosterSlotContextMenu__sqGen", 
    "_getVehicleItems", 
    "_isVisible", 
    "buyMore", 
    "takeOff", 
    "unload"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BattleBoosterSlotContextMenu._getVehicleItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BattleBoosterSlotContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/battle_booster.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BattleBoosterSlotContextMenu._isVisible

- Kind: method
- Signature: (self, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BattleBoosterSlotContextMenu", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "label"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/battle_booster.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BattleBoosterSlotContextMenu.buyMore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BattleBoosterSlotContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/cm_handlers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BattleBoosterSlotContextMenu.takeOff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BattleBoosterSlotContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/cm_handlers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BattleBoosterSlotContextMenu.unload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BattleBoosterSlotContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/cm_handlers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.CMLabel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ACTIVATE", 
    "ADD_TO_COMPARE", 
    "BUY", 
    "BUY_MORE", 
    "CONVERT_BLUEPRINT", 
    "CONVERT_BLUEPRINT_MAX", 
    "DECONSTRUCT", 
    "EXCHANGE", 
    "GO_TO_COLLECTION", 
    "INFORMATION", 
    "NATION_CHANGE", 
    "PREVIEW", 
    "PREVIEW_CUSTOMIZATION", 
    "REMOVE", 
    "RESTORE", 
    "SALE_OPTION", 
    "SELL", 
    "SHOW_BLUEPRINT", 
    "SHOW_IN_HANGAR", 
    "STATS", 
    "UPGRADE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.HangarBattleBoosterSlotContextMenu

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_HangarBattleBoosterSlotContextMenu__unloadAction", 
    "_doPutOnAction", 
    "_getVehicleItems", 
    "_isVisible", 
    "_sqGen", 
    "buyMore", 
    "takeOffFromSlot", 
    "unload"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base_equipment.BaseHangarEquipmentSlotContextMenu"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.HangarBattleBoosterSlotContextMenu._HangarBattleBoosterSlotContextMenu__unloadAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.HangarBattleBoosterSlotContextMenu", 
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

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.HangarBattleBoosterSlotContextMenu._doPutOnAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.HangarBattleBoosterSlotContextMenu", 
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

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.HangarBattleBoosterSlotContextMenu._getVehicleItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.HangarBattleBoosterSlotContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/battle_booster.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.HangarBattleBoosterSlotContextMenu._isVisible

- Kind: method
- Signature: (self, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.HangarBattleBoosterSlotContextMenu", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "label"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/battle_booster.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.HangarBattleBoosterSlotContextMenu.buyMore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.HangarBattleBoosterSlotContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/cm_handlers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.HangarBattleBoosterSlotContextMenu.takeOffFromSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.HangarBattleBoosterSlotContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/cm_handlers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.HangarBattleBoosterSlotContextMenu.unload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.HangarBattleBoosterSlotContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/cm_handlers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.SequenceIDGenerator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.SequenceIDGenerator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.SequenceIDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.SequenceIDGenerator.currSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.SequenceIDGenerator.max

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.SequenceIDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.SequenceIDGenerator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.SequenceIDGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/ids_generators.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.SequenceIDGenerator.nextSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.SequenceIDGenerator"
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.TankSetupCMLabel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "DEMOUNT", 
    "DEMOUNT_FROM_SETUP", 
    "DEMOUNT_FROM_SETUPS", 
    "DESTROY", 
    "PUT_ON_FIRST", 
    "PUT_ON_LIST", 
    "PUT_ON_SECOND", 
    "PUT_ON_THIRD", 
    "SELECT", 
    "TAKE_OFF", 
    "UNLOAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.TankSetupConstants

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

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.TankSetupConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.TankSetupConstants", 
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

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.TankSetupSoundEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ACCEPT", 
    "AMMO_SINGLE_MINUS", 
    "AMMO_SINGLE_PLUS", 
    "CONSUMABLES_DEMOUNT", 
    "CONSUMABLES_MOUNT", 
    "EQUIPMENT_BONUS", 
    "EQUIPMENT_DEMOUNT", 
    "EQUIPMENT_DEMOUNT_KIT", 
    "EQUIPMENT_DESTROY", 
    "EQUIPMENT_MOUNT", 
    "EQUIPMENT_SLOT_PREFIX", 
    "EQUIPMENT_SWAP", 
    "INSTRUCTIONS_DEMOUNT", 
    "INSTRUCTIONS_EQUIP_NOT_SUITABLE", 
    "INSTRUCTIONS_MOUNT", 
    "RTPC_SHELLS_PROGRESS_BAR", 
    "SELECT_VIEW", 
    "STATE_PLACE", 
    "STATE_PLACE_ENTER", 
    "STATE_PLACE_GARAGE", 
    "VIEW_ENTER", 
    "VIEW_EXIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "func", 
      "cbname", 
      "cbwrapper"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "callback", 
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "func", 
      "stepCallback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.option

- Kind: function
- Signature: (order, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "order", 
      "label"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/shared/cm_handlers.py", 
    "first_line": 40, 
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

- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu._doPutOnAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu._getVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu._isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu._makePutOnAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu._postProcessLayoutAfterSwap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu._putOnAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu._showInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu._upgradeEquipment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu.putOnFirst (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu.putOnSecond (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu.putOnThird (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu.showInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu.upgrade (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseHangarEquipmentSlotContextMenu — INHERITS → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseItemContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseItemContextMenu._getOptionCustomData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseItemContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseItemContextMenu._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseItemContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseItemContextMenu._isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseItemContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseItemContextMenu._sendPutOnSlotAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseItemContextMenu — INHERITS → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel._initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel.getDealPanelType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel.getFilterType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel.getSlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel.getSlotsType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel.getSyncInitiator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel.getTabsType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel.setSlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel.setSyncInitiator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel.dealPanel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel.filter (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel.tabs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSetupModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSlotContextMenu._isItemInInventory (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSlotContextMenu._isItemInOtherLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSlotContextMenu._isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSlotContextMenu._sendPutOnSlotAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BaseSlotContextMenu — INHERITS → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseTankSetupContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BattleBoosterItemContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BattleBoosterItemContextMenu._getVehicleItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BattleBoosterItemContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BattleBoosterItemContextMenu._isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BattleBoosterItemContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BattleBoosterItemContextMenu.buyMore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BattleBoosterItemContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BattleBoosterItemContextMenu.select (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BattleBoosterItemContextMenu — INHERITS → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseItemContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BattleBoosterSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BattleBoosterSlotContextMenu._getVehicleItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BattleBoosterSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BattleBoosterSlotContextMenu._isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BattleBoosterSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BattleBoosterSlotContextMenu.buyMore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BattleBoosterSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BattleBoosterSlotContextMenu.takeOff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BattleBoosterSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BattleBoosterSlotContextMenu.unload (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.BattleBoosterSlotContextMenu — INHERITS → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.BaseSlotContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.CMLabel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.HangarBattleBoosterSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.HangarBattleBoosterSlotContextMenu._HangarBattleBoosterSlotContextMenu__unloadAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.HangarBattleBoosterSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.HangarBattleBoosterSlotContextMenu._doPutOnAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.HangarBattleBoosterSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.HangarBattleBoosterSlotContextMenu._getVehicleItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.HangarBattleBoosterSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.HangarBattleBoosterSlotContextMenu._isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.HangarBattleBoosterSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.HangarBattleBoosterSlotContextMenu.buyMore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.HangarBattleBoosterSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.HangarBattleBoosterSlotContextMenu.takeOffFromSlot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.HangarBattleBoosterSlotContextMenu — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.HangarBattleBoosterSlotContextMenu.unload (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.HangarBattleBoosterSlotContextMenu — INHERITS → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base_equipment.BaseHangarEquipmentSlotContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.SequenceIDGenerator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.SequenceIDGenerator.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.SequenceIDGenerator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.SequenceIDGenerator.max (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.SequenceIDGenerator — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.SequenceIDGenerator.next (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.SequenceIDGenerator — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.SequenceIDGenerator — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.SequenceIDGenerator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.TankSetupCMLabel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.TankSetupConstants — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.TankSetupConstants._initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.TankSetupConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster.TankSetupSoundEvents — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster — IMPORTS → SoundGroups (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster — IMPORTS → gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.battle_booster — IMPORTS → gui.shop (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:35:26Z | runtime_introspection | Read-only REPL inventory: 71 symbols and 70 relationships.
