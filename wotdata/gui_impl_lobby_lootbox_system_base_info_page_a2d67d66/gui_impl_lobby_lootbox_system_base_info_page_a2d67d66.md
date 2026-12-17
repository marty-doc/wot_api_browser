# gui.impl.lobby.lootbox_system.base.info_page runtime API

- Module: gui.impl.lobby.lootbox_system.base.info_page
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:21:52Z
- Symbols: 163
- Resources: 0

## Runtime symbols

### gui.impl.lobby.lootbox_system.base.info_page

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "BoxModel", 
    "Enum", 
    "ILootBoxSystemController", 
    "InfoPage", 
    "InfoPageModel", 
    "InfoPageWindow", 
    "LOOT_BOXES_SELECTED_BOX", 
    "R", 
    "SlotModel", 
    "ViewComponent", 
    "ViewID", 
    "Views", 
    "Waiting", 
    "WindowFlags", 
    "WindowImpl", 
    "_InfoPageSetting", 
    "absolute_import", 
    "createBackportTooltipDecorator", 
    "createTooltipContentDecorator", 
    "dependency", 
    "fillIntsArray", 
    "first", 
    "getInfoPageSettings", 
    "getServerUTCTime", 
    "hasExternalLootList", 
    "isShopVisible", 
    "openExternalLootList", 
    "packBonusModelAndTooltipData", 
    "playInfopageEnterSound", 
    "playInfopageExitSound", 
    "replaceNoneKwargsModel", 
    "showItemPreview", 
    "typing"
  ]
}

### gui.impl.lobby.lootbox_system.base.info_page.BoxModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getCategory", 
    "getCount", 
    "getCountToGuaranteed", 
    "getGuaranteedLimit", 
    "getRerollCurrency", 
    "getRerollPrices", 
    "getRerollPricesType", 
    "getSlots", 
    "getSlotsType", 
    "setCategory", 
    "setCount", 
    "setCountToGuaranteed", 
    "setGuaranteedLimit", 
    "setRerollCurrency", 
    "setRerollPrices", 
    "setSlots"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.lootbox_system.base.info_page.BoxModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.BoxModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/box_model.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.BoxModel.getCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.BoxModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/box_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.BoxModel.getCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.BoxModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/box_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.BoxModel.getCountToGuaranteed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.BoxModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/box_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.BoxModel.getGuaranteedLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.BoxModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/box_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.BoxModel.getRerollCurrency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.BoxModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/box_model.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.BoxModel.getRerollPrices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.BoxModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/box_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.BoxModel.getRerollPricesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.BoxModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/box_model.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.BoxModel.getSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.BoxModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/box_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.BoxModel.getSlotsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.BoxModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/box_model.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.BoxModel.setCategory

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.BoxModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/box_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.BoxModel.setCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.BoxModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/box_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.BoxModel.setCountToGuaranteed

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.BoxModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/box_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.BoxModel.setGuaranteedLimit

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.BoxModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/box_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.BoxModel.setRerollCurrency

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.BoxModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/box_model.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.BoxModel.setRerollPrices

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.BoxModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/box_model.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.BoxModel.setSlots

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.BoxModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/box_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.lootbox_system.base.info_page.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.Enum", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "cls", 
      "name", 
      "module", 
      "filter", 
      "source"
    ], 
    "code_flags": 3, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 789, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "eventNames", 
    "getActiveBoxes", 
    "getActiveEvents", 
    "getActiveTime", 
    "getBox", 
    "getBoxInfo", 
    "getBoxInfoByCategory", 
    "getBoxes", 
    "getBoxesCount", 
    "getBoxesCountToGuaranteed", 
    "getBoxesIDs", 
    "getBoxesInfo", 
    "getBoxesPriority", 
    "getPendingRerollRewards", 
    "getSetting", 
    "getStatistics", 
    "isActive", 
    "isAvailable", 
    "isEnabled", 
    "isEnoughMoneyForReroll", 
    "isLootBoxesAvailable", 
    "mainEntryPoint", 
    "onBoxesAvailabilityChanged", 
    "onBoxesConfigUpdated", 
    "onBoxesCountChanged", 
    "onBoxesInfoUpdated", 
    "onBoxesUpdated", 
    "onStatusChanged", 
    "resetStatistics", 
    "setSetting", 
    "useStats"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.eventNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getActiveBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3485, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getActiveEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getActiveTime

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3469, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getBox

- Kind: method
- Signature: (self, eventName, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "category"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3511, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getBoxInfo

- Kind: method
- Signature: (self, boxID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boxID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getBoxInfoByCategory

- Kind: method
- Signature: (self, boxCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boxCategory"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getBoxesCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "category"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getBoxesCountToGuaranteed

- Kind: method
- Signature: (self, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "category"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getBoxesIDs

- Kind: method
- Signature: (self, boxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boxType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3481, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getBoxesInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3504, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getBoxesPriority

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getPendingRerollRewards

- Kind: method
- Signature: (self, eventName, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "category"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getSetting

- Kind: method
- Signature: (self, eventName, setting)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "setting"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getStatistics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "boxID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.isActive

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3428, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.isAvailable

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3424, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.isEnabled

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3432, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.isEnoughMoneyForReroll

- Kind: method
- Signature: (self, box)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "box"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.isLootBoxesAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.mainEntryPoint

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.resetStatistics

- Kind: method
- Signature: (self, boxIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "boxIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3457, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.setSetting

- Kind: method
- Signature: (self, eventName, setting, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventName", 
      "setting", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.useStats

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.InfoPage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "_InfoPage__baseWindowID", 
    "_InfoPage__fillChosenCategory", 
    "_InfoPage__lootBoxes", 
    "_InfoPage__onBoxesCountChange", 
    "_InfoPage__onClose", 
    "_InfoPage__onStatusChange", 
    "_InfoPage__showExternalLootList", 
    "_InfoPage__showIntroPage", 
    "_InfoPage__showPreview", 
    "_InfoPage__showShop", 
    "_InfoPage__sortedSlotsIDs", 
    "_InfoPage__updateBoxes", 
    "_InfoPage__updateCategory", 
    "_InfoPage__updateState", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getBonusPacker", 
    "_getEvents", 
    "_onLoaded", 
    "_onLoading", 
    "_setLootBox", 
    "_setLootBoxSlot", 
    "createToolTip", 
    "createToolTipContent", 
    "getTooltipData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.lootbox_system.base.info_page.InfoPage._InfoPage__fillChosenCategory

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "category", 
      "box"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/info_page.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.InfoPage._InfoPage__onBoxesCountChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/info_page.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.InfoPage._InfoPage__onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/info_page.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.InfoPage._InfoPage__onStatusChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/info_page.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.InfoPage._InfoPage__showExternalLootList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/info_page.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.InfoPage._InfoPage__showIntroPage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/info_page.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.InfoPage._InfoPage__showPreview

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/info_page.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.InfoPage._InfoPage__showShop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/info_page.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.InfoPage._InfoPage__sortedSlotsIDs

- Kind: method
- Signature: (self, slotsInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotsInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/info_page.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.InfoPage._InfoPage__updateBoxes

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.InfoPage._InfoPage__updateCategory

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "ctx", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/info_page.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.InfoPage._InfoPage__updateState

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.InfoPage._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/info_page.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.InfoPage._getBonusPacker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/info_page.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.InfoPage._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/info_page.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.InfoPage._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/info_page.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.InfoPage._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/info_page.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.InfoPage._setLootBox

- Kind: method
- Signature: (self, box)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "box"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/info_page.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.InfoPage._setLootBoxSlot

- Kind: method
- Signature: (self, probability, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "probability", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/info_page.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.InfoPage.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 19, 
    "defaults": [], 
    "filename": "scripts/client/gui/lootbox_system/base/decorators.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.InfoPage.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPage", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 19, 
    "defaults": [], 
    "filename": "scripts/client/gui/lootbox_system/base/decorators.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.InfoPage.getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/info_page.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.InfoPage.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPage"
}

### gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_initialize", 
    "getBoxes", 
    "getBoxesType", 
    "getChosenCategory", 
    "getEventExpireTime", 
    "getEventName", 
    "getHasLootListLink", 
    "getHasShopButton", 
    "getHasVideoButton", 
    "onChosenCategory", 
    "onClose", 
    "onPreview", 
    "onShowLootList", 
    "onShowShop", 
    "onShowVideo", 
    "setBoxes", 
    "setChosenCategory", 
    "setEventExpireTime", 
    "setEventName", 
    "setHasLootListLink", 
    "setHasShopButton", 
    "setHasVideoButton"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/info_page_model.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.getBoxes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/info_page_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.getBoxesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/info_page_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.getChosenCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/info_page_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.getEventExpireTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/info_page_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.getEventName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/info_page_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.getHasLootListLink

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/info_page_model.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.getHasShopButton

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/info_page_model.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.getHasVideoButton

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/info_page_model.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.setBoxes

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/info_page_model.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.setChosenCategory

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/info_page_model.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.setEventExpireTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/info_page_model.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.setEventName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/info_page_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.setHasLootListLink

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/info_page_model.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.setHasShopButton

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/info_page_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.setHasVideoButton

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/info_page_model.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.InfoPageWindow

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

### gui.impl.lobby.lootbox_system.base.info_page.LOOT_BOXES_SELECTED_BOX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.lootbox_system.base.info_page.SlotModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "bonuses", 
    "getBonusesType", 
    "getProbability", 
    "setProbability"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.lootbox_system.base.info_page.SlotModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.SlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/slot_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.SlotModel.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.SlotModel"
}

### gui.impl.lobby.lootbox_system.base.info_page.SlotModel.getBonusesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.SlotModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/slot_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.SlotModel.getProbability

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.SlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/slot_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.SlotModel.setProbability

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.SlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/slot_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "resId"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uid"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 250, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "viewFactory"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 176, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 232, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "posId", 
      "child"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ViewComponent", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "uid", 
      "destroy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ViewComponent"
}

### gui.impl.lobby.lootbox_system.base.info_page.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ViewComponent"
}

### gui.impl.lobby.lootbox_system.base.info_page.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "posId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ViewComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ViewComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_component.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.ViewID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "AUTOOPEN", 
    "INFO", 
    "INTRO", 
    "MAIN", 
    "SHOP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### gui.impl.lobby.lootbox_system.base.info_page.Views

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_ViewsResolver__loaders", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.lootbox_system.base.common._ViewsResolver"
}

### gui.impl.lobby.lootbox_system.base.info_page.Waiting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.lootbox_system.base.info_page.Waiting._Waiting__getWaiting

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.Waiting.cancelCallback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.Waiting.close

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.Waiting.getSuspendedWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.Waiting.getWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.Waiting.getWaitingView

- Kind: method
- Signature: (cls, overlapsUI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "overlapsUI"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.Waiting.hide

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.Waiting.isOpened

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.Waiting.isResumeLocked

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.Waiting.isSuspended

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.Waiting.isVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.Waiting.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.Waiting", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "lockerID", 
      "hard"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.Waiting.rollback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.Waiting.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.Waiting", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "cls", 
      "message", 
      "isSingle", 
      "interruptCallback", 
      "overlapsUI", 
      "isAlwaysOnTop", 
      "backgroundImage", 
      "softStart", 
      "showBg"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "", 
      "True", 
      "False", 
      "", 
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.Waiting.snapshort

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.Waiting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.Waiting.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.Waiting", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "lockerID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/Waiting.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.WindowFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.lootbox_system.base.info_page.WindowImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.lobby.lootbox_system.base.info_page.WindowImpl._onClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.WindowImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.WindowImpl._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.WindowImpl._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.WindowImpl._onMinimize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.WindowImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.WindowImpl.area

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.WindowImpl"
}

### gui.impl.lobby.lootbox_system.base.info_page.WindowImpl.cascade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.WindowImpl.center

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.WindowImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.WindowImpl.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.WindowImpl", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "x", 
      "y", 
      "xAnchor", 
      "yAnchor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "2"
    ], 
    "filename": "scripts/client/gui/impl/pub/window_impl.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.WindowImpl.windowModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.WindowImpl"
}

### gui.impl.lobby.lootbox_system.base.info_page._InfoPageSetting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "VIDEO", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### gui.impl.lobby.lootbox_system.base.info_page.createBackportTooltipDecorator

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
    "filename": "scripts/client/gui/lootbox_system/base/decorators.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.createTooltipContentDecorator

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
    "filename": "scripts/client/gui/lootbox_system/base/decorators.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.fillIntsArray

- Kind: function
- Signature: (numbers, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "numbers", 
      "array"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.getInfoPageSettings

- Kind: function
- Signature: (eventName, setting)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "eventName", 
      "setting"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lootbox_system/base/utils.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.getServerUTCTime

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
    "filename": "scripts/client/helpers/time_utils.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.hasExternalLootList

- Kind: function
- Signature: (eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lootbox_system/base/utils.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.isShopVisible

- Kind: function
- Signature: (eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lootbox_system/base/utils.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.openExternalLootList

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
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

### gui.impl.lobby.lootbox_system.base.info_page.packBonusModelAndTooltipData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "bonuses", 
      "bonusModelsList", 
      "eventName", 
      "tooltipData", 
      "merge", 
      "packer", 
      "showLootboxCompensation"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "False", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/lootbox_system/base/bonuses_packers.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.playInfopageEnterSound

- Kind: function
- Signature: (eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/lootbox_system/base/sound.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.playInfopageExitSound

- Kind: function
- Signature: (eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/lootbox_system/base/sound.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.replaceNoneKwargsModel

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
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/wrappers/function_helpers.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.info_page.showItemPreview

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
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

- gui.impl.lobby.lootbox_system.base.info_page.BoxModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.BoxModel._initialize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.BoxModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.BoxModel.getCategory (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.BoxModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.BoxModel.getCount (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.BoxModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.BoxModel.getCountToGuaranteed (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.BoxModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.BoxModel.getGuaranteedLimit (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.BoxModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.BoxModel.getRerollCurrency (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.BoxModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.BoxModel.getRerollPrices (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.BoxModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.BoxModel.getRerollPricesType (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.BoxModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.BoxModel.getSlots (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.BoxModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.BoxModel.getSlotsType (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.BoxModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.BoxModel.setCategory (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.BoxModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.BoxModel.setCount (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.BoxModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.BoxModel.setCountToGuaranteed (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.BoxModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.BoxModel.setGuaranteedLimit (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.BoxModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.BoxModel.setRerollCurrency (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.BoxModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.BoxModel.setRerollPrices (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.BoxModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.BoxModel.setSlots (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.BoxModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.info_page.Enum — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.Enum._convert (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getActiveBoxes (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getActiveEvents (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getActiveTime (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getBox (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getBoxInfo (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getBoxInfoByCategory (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getBoxes (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getBoxesCount (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getBoxesCountToGuaranteed (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getBoxesIDs (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getBoxesInfo (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getBoxesPriority (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getPendingRerollRewards (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getSetting (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getStatistics (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.isActive (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.isAvailable (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.isEnoughMoneyForReroll (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.resetStatistics (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.setSetting (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.useStats (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.eventNames (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.isLootBoxesAvailable (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.mainEntryPoint (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel._initialize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.getBoxes (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.getBoxesType (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.getChosenCategory (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.getEventExpireTime (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.getEventName (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.getHasLootListLink (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.getHasShopButton (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.getHasVideoButton (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.setBoxes (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.setChosenCategory (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.setEventExpireTime (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.setEventName (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.setHasLootListLink (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.setHasShopButton (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.setHasVideoButton (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPageWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPage — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.InfoPage._InfoPage__fillChosenCategory (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPage — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.InfoPage._InfoPage__onBoxesCountChange (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPage — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.InfoPage._InfoPage__onClose (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPage — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.InfoPage._InfoPage__onStatusChange (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPage — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.InfoPage._InfoPage__showExternalLootList (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPage — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.InfoPage._InfoPage__showIntroPage (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPage — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.InfoPage._InfoPage__showPreview (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPage — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.InfoPage._InfoPage__showShop (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPage — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.InfoPage._InfoPage__sortedSlotsIDs (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPage — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.InfoPage._InfoPage__updateBoxes (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPage — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.InfoPage._InfoPage__updateCategory (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPage — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.InfoPage._InfoPage__updateState (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPage — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.InfoPage._finalize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPage — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.InfoPage._getBonusPacker (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPage — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.InfoPage._getEvents (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPage — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.InfoPage._onLoaded (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPage — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.InfoPage._onLoading (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPage — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.InfoPage._setLootBox (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPage — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.InfoPage._setLootBoxSlot (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPage — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.InfoPage.createToolTip (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPage — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.InfoPage.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPage — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.InfoPage.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPage — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.info_page.InfoPage.viewModel (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPage — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.info_page.SlotModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.SlotModel._initialize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.SlotModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.SlotModel.getBonusesType (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.SlotModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.SlotModel.getProbability (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.SlotModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.SlotModel.setProbability (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.SlotModel — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.info_page.SlotModel.bonuses (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.info_page.SlotModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.info_page.ViewComponent — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ViewComponent — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ViewComponent — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ViewComponent — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ViewComponent — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ViewComponent — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ViewComponent — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ViewComponent — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ViewComponent — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ViewComponent — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ViewComponent — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ViewComponent — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ViewComponent — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ViewComponent — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ViewComponent — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ViewComponent — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ViewComponent — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ViewComponent — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ViewComponent — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.info_page.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.info_page.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.info_page.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.info_page.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.info_page.ViewID — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.info_page.ViewID — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.info_page.Waiting — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.Waiting — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.Waiting.cancelCallback (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.Waiting — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.Waiting.close (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.Waiting — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.Waiting — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.Waiting.getWaiting (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.Waiting — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.Waiting.getWaitingView (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.Waiting — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.Waiting.hide (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.Waiting — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.Waiting.isOpened (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.Waiting — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.Waiting.isResumeLocked (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.Waiting — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.Waiting.isSuspended (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.Waiting — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.Waiting.isVisible (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.Waiting — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.Waiting.resume (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.Waiting — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.Waiting.rollback (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.Waiting — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.Waiting.show (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.Waiting — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.Waiting.snapshort (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.Waiting — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.Waiting.suspend (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.Waiting — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.info_page.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.info_page.WindowImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.WindowImpl._onClosed (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.WindowImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.WindowImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.WindowImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.WindowImpl._onMinimize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.WindowImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.WindowImpl.cascade (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.WindowImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.WindowImpl.center (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.WindowImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.info_page.WindowImpl.move (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.WindowImpl — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.info_page.WindowImpl.area (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.info_page.WindowImpl — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.info_page.WindowImpl.windowModel (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.info_page.WindowImpl — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.info_page._InfoPageSetting — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.info_page._InfoPageSetting — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.info_page — EXPOSES_RUNTIME_INSTANCE → gui.lootbox_system.base.common._ViewsResolver (Instance found in module global namespace)
- gui.impl.lobby.lootbox_system.base.info_page — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.lootbox_system.base.info_page — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:21:52Z | runtime_introspection | Read-only REPL inventory: 163 symbols and 151 relationships.
