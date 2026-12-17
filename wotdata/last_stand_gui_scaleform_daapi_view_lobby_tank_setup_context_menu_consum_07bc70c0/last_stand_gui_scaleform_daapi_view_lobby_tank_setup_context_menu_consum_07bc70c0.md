# last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable runtime API

- Module: last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:02:21Z
- Symbols: 44
- Resources: 0

## Runtime symbols

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ActionTypes", 
    "ActionsFactory", 
    "BaseSetupModel", 
    "HangarConsumableSlotContextMenu", 
    "LSHangarConsumableSlotContextMenu", 
    "LSTankSetupConstants", 
    "SequenceIDGenerator", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "consumableDecorator", 
    "getLSConsumables", 
    "showModuleInfo"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.ActionTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "BUY_AND_INSTALL_LS_CONSUMABLES_ACTION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel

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

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel", 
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

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel.dealPanel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel"
}

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel.filter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel"
}

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel.getDealPanelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel", 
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

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel.getFilterType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel", 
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

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel.getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel", 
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

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel.getSlotsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel", 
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

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel.getSyncInitiator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel", 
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

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel.getTabsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel", 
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

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel.setSlots

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel", 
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

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel.setSyncInitiator

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel", 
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

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel.tabs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel"
}

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_doPutOnAction", 
    "_getOptionCustomData", 
    "_getVehicleItems", 
    "_initFlashValues", 
    "_putOnAction", 
    "_sqGen", 
    "_unloadAction", 
    "buyMore", 
    "takeOffFromSlot", 
    "unload"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base_equipment.BaseHangarEquipmentSlotContextMenu"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu._doPutOnAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu", 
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

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu._getOptionCustomData

- Kind: method
- Signature: (self, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "label"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/consumable.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu._getVehicleItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/consumable.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu._initFlashValues

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/consumable.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu._putOnAction

- Kind: method
- Signature: (self, onId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/consumable.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu._unloadAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu", 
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

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu.buyMore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu", 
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

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu.takeOffFromSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu", 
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

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu.unload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu", 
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

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_doPutOnAction", 
    "_getOptionCustomData", 
    "_getVehicleItems", 
    "_putOnAction", 
    "_showInfo", 
    "_sqGen", 
    "_unloadAction"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu._doPutOnAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu", 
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

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu._getOptionCustomData

- Kind: method
- Signature: (self, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "label"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/consumable.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu._getVehicleItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/lobby/tank_setup/context_menu/consumable.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu._putOnAction

- Kind: method
- Signature: (self, onId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/lobby/tank_setup/context_menu/consumable.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu._showInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/lobby/tank_setup/context_menu/consumable.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu._unloadAction

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu", 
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

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSTankSetupConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "LS_CONSUMABLES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.SequenceIDGenerator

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

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.SequenceIDGenerator.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.SequenceIDGenerator", 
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

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.SequenceIDGenerator.currSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.SequenceIDGenerator"
}

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.SequenceIDGenerator.max

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.SequenceIDGenerator", 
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

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.SequenceIDGenerator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.SequenceIDGenerator", 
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

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.SequenceIDGenerator.nextSequenceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.SequenceIDGenerator"
}

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.adisp_async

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

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.adisp_process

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

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.consumableDecorator

- Kind: function
- Signature: (originalClass)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "originalClass"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/tank_setup/context_menu/consumable.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.getLSConsumables

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/LSAccountEquipmentController.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.showModuleInfo

- Kind: function
- Signature: (itemCD, vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemCD", 
      "vehicleDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/shared/event_dispatcher.py", 
    "first_line": 214, 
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

- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.ActionTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel._initialize (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel.getDealPanelType (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel.getFilterType (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel.getSlots (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel.getSlotsType (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel.getSyncInitiator (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel.getTabsType (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel.setSlots (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel.setSyncInitiator (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel.dealPanel (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel.filter (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel.tabs (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.BaseSetupModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu._doPutOnAction (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu._getOptionCustomData (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu._getVehicleItems (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu._initFlashValues (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu._putOnAction (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu._unloadAction (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu.buyMore (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu.takeOffFromSlot (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu.unload (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu — INHERITS → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base_equipment.BaseHangarEquipmentSlotContextMenu (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu._doPutOnAction (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu._getOptionCustomData (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu._getVehicleItems (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu._putOnAction (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu._showInfo (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu._unloadAction (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSHangarConsumableSlotContextMenu — INHERITS → gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.HangarConsumableSlotContextMenu (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.LSTankSetupConstants — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.SequenceIDGenerator — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.SequenceIDGenerator.clear (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.SequenceIDGenerator — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.SequenceIDGenerator.max (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.SequenceIDGenerator — DECLARES_METHOD → last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.SequenceIDGenerator.next (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.SequenceIDGenerator — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.SequenceIDGenerator — DECLARES_PROPERTY → last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable.SequenceIDGenerator — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.lobby.tank_setup.context_menu.consumable — IMPORTS → gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:02:21Z | runtime_introspection | Read-only REPL inventory: 44 symbols and 39 relationships.
