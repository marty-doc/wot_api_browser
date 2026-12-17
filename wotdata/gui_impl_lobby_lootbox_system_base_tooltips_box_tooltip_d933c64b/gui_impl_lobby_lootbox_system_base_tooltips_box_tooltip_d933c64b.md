# gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip runtime API

- Module: gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:21:55Z
- Symbols: 70
- Resources: 0

## Runtime symbols

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BoxCompensationTooltip", 
    "BoxCompensationTooltipModel", 
    "BoxTooltip", 
    "BoxTooltipBase", 
    "BoxTooltipModel", 
    "ILootBoxSystemController", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "dependency"
  ]
}

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipBase"
  ]
}

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getBoxCategory", 
    "getBoxesCountToGuaranteed", 
    "getEventName", 
    "setBoxCategory", 
    "setBoxesCountToGuaranteed", 
    "setEventName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/tooltips/box_compensation_tooltip_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel.getBoxCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/tooltips/box_compensation_tooltip_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel.getBoxesCountToGuaranteed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/tooltips/box_compensation_tooltip_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel.getEventName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/tooltips/box_compensation_tooltip_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel.setBoxCategory

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/tooltips/box_compensation_tooltip_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel.setBoxesCountToGuaranteed

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/tooltips/box_compensation_tooltip_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel.setEventName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/tooltips/box_compensation_tooltip_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipBase"
  ]
}

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_BoxTooltipBase__boxCategory", 
    "_BoxTooltipBase__eventName", 
    "_BoxTooltipBase__lootBoxes", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipBase._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipBase", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/tooltips/box_tooltip.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipBase.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipBase"
}

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getBoxCategory", 
    "getBoxesCountToGuaranteed", 
    "getEventName", 
    "setBoxCategory", 
    "setBoxesCountToGuaranteed", 
    "setEventName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/tooltips/box_tooltip_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel.getBoxCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/tooltips/box_tooltip_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel.getBoxesCountToGuaranteed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/tooltips/box_tooltip_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel.getEventName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/tooltips/box_tooltip_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel.setBoxCategory

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/tooltips/box_tooltip_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel.setBoxesCountToGuaranteed

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/tooltips/box_tooltip_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel.setEventName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/tooltips/box_tooltip_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController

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

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.eventNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getActiveBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getActiveEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getActiveTime

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getBox

- Kind: method
- Signature: (self, eventName, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getBoxInfo

- Kind: method
- Signature: (self, boxID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getBoxInfoByCategory

- Kind: method
- Signature: (self, boxCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getBoxesCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getBoxesCountToGuaranteed

- Kind: method
- Signature: (self, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getBoxesIDs

- Kind: method
- Signature: (self, boxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getBoxesInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getBoxesPriority

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getPendingRerollRewards

- Kind: method
- Signature: (self, eventName, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getSetting

- Kind: method
- Signature: (self, eventName, setting)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getStatistics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.isActive

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.isAvailable

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.isEnabled

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.isEnoughMoneyForReroll

- Kind: method
- Signature: (self, box)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.isLootBoxesAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.mainEntryPoint

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.resetStatistics

- Kind: method
- Signature: (self, boxIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.setSetting

- Kind: method
- Signature: (self, eventName, setting, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.useStats

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl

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

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings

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

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings", 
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

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings"
}

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings"
}

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings"
}

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings"
}

### gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel.getBoxCategory (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel.getBoxesCountToGuaranteed (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel.getEventName (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel.setBoxCategory (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel.setBoxesCountToGuaranteed (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel.setEventName (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxCompensationTooltip — INHERITS → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipBase (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipBase — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipBase._onLoading (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipBase — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipBase.viewModel (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipBase — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel.getBoxCategory (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel.getBoxesCountToGuaranteed (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel.getEventName (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel.setBoxCategory (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel.setBoxesCountToGuaranteed (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel.setEventName (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltip — INHERITS → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.BoxTooltipBase (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getActiveBoxes (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getActiveEvents (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getActiveTime (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getBox (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getBoxInfo (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getBoxInfoByCategory (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getBoxes (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getBoxesCount (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getBoxesCountToGuaranteed (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getBoxesIDs (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getBoxesInfo (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getBoxesPriority (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getPendingRerollRewards (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getSetting (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.getStatistics (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.isActive (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.isAvailable (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.isEnoughMoneyForReroll (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.resetStatistics (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.setSetting (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.useStats (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.eventNames (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.isLootBoxesAvailable (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController.mainEntryPoint (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ILootBoxSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.tooltips.box_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:21:55Z | runtime_introspection | Read-only REPL inventory: 70 symbols and 72 relationships.
