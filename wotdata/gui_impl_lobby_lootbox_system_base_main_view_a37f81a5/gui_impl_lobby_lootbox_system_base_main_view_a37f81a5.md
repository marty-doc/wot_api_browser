# gui.impl.lobby.lootbox_system.base.main_view runtime API

- Module: gui.impl.lobby.lootbox_system.base.main_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:21:53Z
- Symbols: 106
- Resources: 0

## Runtime symbols

### gui.impl.lobby.lootbox_system.base.main_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ILootBoxSystemController", 
    "LOOT_BOXES_INTRO_VIDEO_SHOWN", 
    "MainView", 
    "MainViewImpl", 
    "MainViewModel", 
    "MainViewPresenters", 
    "MainWindow", 
    "PresentersMap", 
    "R", 
    "SubViewID", 
    "TYPE_CHECKING", 
    "ViewID", 
    "Views", 
    "Waiting", 
    "WindowFlags", 
    "WindowImpl", 
    "dependency", 
    "deque", 
    "enterLootBoxesSoundState", 
    "exitLootBoxesSoundState"
  ]
}

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController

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

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.eventNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getActiveBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController", 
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

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getActiveEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController", 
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

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getActiveTime

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController", 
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

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getBox

- Kind: method
- Signature: (self, eventName, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController", 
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

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getBoxInfo

- Kind: method
- Signature: (self, boxID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController", 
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

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getBoxInfoByCategory

- Kind: method
- Signature: (self, boxCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController", 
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

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController", 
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

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getBoxesCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController", 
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

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getBoxesCountToGuaranteed

- Kind: method
- Signature: (self, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController", 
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

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getBoxesIDs

- Kind: method
- Signature: (self, boxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController", 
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

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getBoxesInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController", 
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

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getBoxesPriority

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController", 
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

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getPendingRerollRewards

- Kind: method
- Signature: (self, eventName, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController", 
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

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getSetting

- Kind: method
- Signature: (self, eventName, setting)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController", 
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

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getStatistics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController", 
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

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.isActive

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController", 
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

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.isAvailable

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController", 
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

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.isEnabled

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController", 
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

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.isEnoughMoneyForReroll

- Kind: method
- Signature: (self, box)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController", 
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

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.isLootBoxesAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.mainEntryPoint

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController"
}

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.resetStatistics

- Kind: method
- Signature: (self, boxIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController", 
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

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.setSetting

- Kind: method
- Signature: (self, eventName, setting, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController", 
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

### gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.useStats

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController", 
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

### gui.impl.lobby.lootbox_system.base.main_view.LOOT_BOXES_INTRO_VIDEO_SHOWN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.lootbox_system.base.main_view.MainView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_MainView__addSubview", 
    "_MainView__loadPendingSubviews", 
    "_MainView__lootBoxes", 
    "_MainView__onResourcesLoadCompleted", 
    "_MainView__showIntroIfNeeded", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getDefaultSubViewID", 
    "_getEvents", 
    "_getPresentersMap", 
    "_onLoaded", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent", 
    "currentSubview", 
    "switchToSubView", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.lootbox_system.base.common.MainViewImpl"
  ]
}

### gui.impl.lobby.lootbox_system.base.main_view.MainView._MainView__addSubview

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subViewID"
    ], 
    "code_flags": 79, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/main_view.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.lootbox_system.base.main_view.MainView._MainView__loadPendingSubviews

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/main_view.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.main_view.MainView._MainView__onResourcesLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/main_view.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.main_view.MainView._MainView__showIntroIfNeeded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/main_view.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.main_view.MainView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/main_view.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.main_view.MainView._getDefaultSubViewID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/main_view.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.main_view.MainView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/main_view.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.main_view.MainView._getPresentersMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/main_view.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.main_view.MainView._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/main_view.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.lootbox_system.base.main_view.MainView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/main_view.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.lootbox_system.base.main_view.MainView.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/main_view.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.main_view.MainView.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/main_view.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.main_view.MainView.currentSubview

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainView"
}

### gui.impl.lobby.lootbox_system.base.main_view.MainView.switchToSubView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "subViewID", 
      "isBackground"
    ], 
    "code_flags": 79, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/main_view.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.lootbox_system.base.main_view.MainView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainView"
}

### gui.impl.lobby.lootbox_system.base.main_view.MainViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getDefaultSubViewID", 
    "_getPresentersMap", 
    "switchToSubView"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.lootbox_system.base.main_view.MainViewImpl._getDefaultSubViewID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/common.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.main_view.MainViewImpl._getPresentersMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/common.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.main_view.MainViewImpl.switchToSubView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "subViewID", 
      "isBackground"
    ], 
    "code_flags": 79, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/common.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.impl.lobby.lootbox_system.base.main_view.MainViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getHomeType", 
    "getMultipleBoxesRewardsType", 
    "getSingleBoxRewardsType", 
    "getSubViewIDs", 
    "getSubViewIDsType", 
    "home", 
    "multipleBoxesRewards", 
    "onResourcesLoadCompleted", 
    "setSubViewIDs", 
    "singleBoxRewards"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.lootbox_system.base.main_view.MainViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/main_view_model.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.main_view.MainViewModel.getHomeType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/main_view_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.main_view.MainViewModel.getMultipleBoxesRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/main_view_model.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.main_view.MainViewModel.getSingleBoxRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/main_view_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.main_view.MainViewModel.getSubViewIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/main_view_model.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.main_view.MainViewModel.getSubViewIDsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/main_view_model.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.main_view.MainViewModel.home

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainViewModel"
}

### gui.impl.lobby.lootbox_system.base.main_view.MainViewModel.multipleBoxesRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainViewModel"
}

### gui.impl.lobby.lootbox_system.base.main_view.MainViewModel.setSubViewIDs

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/lootbox_system/main_view_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.main_view.MainViewModel.singleBoxRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainViewModel"
}

### gui.impl.lobby.lootbox_system.base.main_view.MainViewPresenters

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_loadHome", 
    "_loadMultipleBoxesRewards", 
    "_loadSingleBoxRewards", 
    "_makeLoadersMap"
  ], 
  "bases": [
    "gui.impl.lobby.lootbox_system.base.common.PresentersMap"
  ]
}

### gui.impl.lobby.lootbox_system.base.main_view.MainViewPresenters._loadHome

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainViewPresenters", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/main_view.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.main_view.MainViewPresenters._loadMultipleBoxesRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainViewPresenters", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/main_view.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.main_view.MainViewPresenters._loadSingleBoxRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainViewPresenters", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/main_view.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.main_view.MainViewPresenters._makeLoadersMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.MainViewPresenters", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/main_view.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.main_view.MainWindow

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

### gui.impl.lobby.lootbox_system.base.main_view.PresentersMap

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_PresentersMap__tryToLoadPresenter", 
    "_makeLoadersMap", 
    "clear", 
    "get", 
    "itervalues"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.lootbox_system.base.main_view.PresentersMap._PresentersMap__tryToLoadPresenter

- Kind: method
- Signature: (self, subViewID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.PresentersMap", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "subViewID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/common.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.main_view.PresentersMap._makeLoadersMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.PresentersMap", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/common.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.main_view.PresentersMap.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.PresentersMap", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/common.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.main_view.PresentersMap.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.PresentersMap", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/common.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.main_view.PresentersMap.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.PresentersMap", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/lootbox_system/base/common.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.main_view.SubViewID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "HOME", 
    "MULTIPLE_BOXES_REWARDS", 
    "SINGLE_BOX_REWARDS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.impl.lobby.lootbox_system.base.main_view.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.impl.lobby.lootbox_system.base.main_view.ViewID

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

### gui.impl.lobby.lootbox_system.base.main_view.Views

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

### gui.impl.lobby.lootbox_system.base.main_view.Waiting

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

### gui.impl.lobby.lootbox_system.base.main_view.Waiting._Waiting__getWaiting

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.Waiting", 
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

### gui.impl.lobby.lootbox_system.base.main_view.Waiting.cancelCallback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.Waiting", 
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

### gui.impl.lobby.lootbox_system.base.main_view.Waiting.close

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.Waiting", 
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

### gui.impl.lobby.lootbox_system.base.main_view.Waiting.getSuspendedWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.Waiting", 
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

### gui.impl.lobby.lootbox_system.base.main_view.Waiting.getWaiting

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.Waiting", 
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

### gui.impl.lobby.lootbox_system.base.main_view.Waiting.getWaitingView

- Kind: method
- Signature: (cls, overlapsUI)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.Waiting", 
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

### gui.impl.lobby.lootbox_system.base.main_view.Waiting.hide

- Kind: method
- Signature: (cls, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.Waiting", 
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

### gui.impl.lobby.lootbox_system.base.main_view.Waiting.isOpened

- Kind: method
- Signature: (cls, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.Waiting", 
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

### gui.impl.lobby.lootbox_system.base.main_view.Waiting.isResumeLocked

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.Waiting", 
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

### gui.impl.lobby.lootbox_system.base.main_view.Waiting.isSuspended

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.Waiting", 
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

### gui.impl.lobby.lootbox_system.base.main_view.Waiting.isVisible

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.Waiting", 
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

### gui.impl.lobby.lootbox_system.base.main_view.Waiting.resume

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.Waiting", 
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

### gui.impl.lobby.lootbox_system.base.main_view.Waiting.rollback

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.Waiting", 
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

### gui.impl.lobby.lootbox_system.base.main_view.Waiting.show

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.Waiting", 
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

### gui.impl.lobby.lootbox_system.base.main_view.Waiting.snapshort

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.Waiting", 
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

### gui.impl.lobby.lootbox_system.base.main_view.Waiting.suspend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.Waiting", 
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

### gui.impl.lobby.lootbox_system.base.main_view.WindowFlags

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

### gui.impl.lobby.lootbox_system.base.main_view.WindowImpl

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

### gui.impl.lobby.lootbox_system.base.main_view.WindowImpl._onClosed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.WindowImpl", 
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

### gui.impl.lobby.lootbox_system.base.main_view.WindowImpl._onDecoratorReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.WindowImpl", 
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

### gui.impl.lobby.lootbox_system.base.main_view.WindowImpl._onDecoratorReleased

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.WindowImpl", 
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

### gui.impl.lobby.lootbox_system.base.main_view.WindowImpl._onMinimize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.WindowImpl", 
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

### gui.impl.lobby.lootbox_system.base.main_view.WindowImpl.area

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.WindowImpl"
}

### gui.impl.lobby.lootbox_system.base.main_view.WindowImpl.cascade

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.WindowImpl", 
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

### gui.impl.lobby.lootbox_system.base.main_view.WindowImpl.center

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.WindowImpl", 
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

### gui.impl.lobby.lootbox_system.base.main_view.WindowImpl.move

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.WindowImpl", 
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

### gui.impl.lobby.lootbox_system.base.main_view.WindowImpl.windowModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.main_view.WindowImpl"
}

### gui.impl.lobby.lootbox_system.base.main_view.deque

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

deque([iterable[, maxlen]]) --> deque object

Build an ordered collection with optimized access from its endpoints.

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "append", 
    "appendleft", 
    "clear", 
    "count", 
    "extend", 
    "extendleft", 
    "maxlen", 
    "pop", 
    "popleft", 
    "remove", 
    "reverse", 
    "rotate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.lootbox_system.base.main_view.enterLootBoxesSoundState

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
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.lootbox_system.base.main_view.exitLootBoxesSoundState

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
    "first_line": 44, 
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

- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getActiveBoxes (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getActiveEvents (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getActiveTime (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getBox (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getBoxInfo (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getBoxInfoByCategory (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getBoxes (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getBoxesCount (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getBoxesCountToGuaranteed (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getBoxesIDs (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getBoxesInfo (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getBoxesPriority (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getPendingRerollRewards (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getSetting (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.getStatistics (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.isActive (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.isAvailable (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.isEnoughMoneyForReroll (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.resetStatistics (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.setSetting (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.useStats (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.eventNames (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.isLootBoxesAvailable (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController.mainEntryPoint (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.main_view.ILootBoxSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.main_view.MainViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.MainViewImpl._getDefaultSubViewID (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.MainViewImpl._getPresentersMap (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainViewImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.MainViewImpl.switchToSubView (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainViewImpl — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.main_view.MainViewModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.MainViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainViewModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.MainViewModel.getHomeType (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainViewModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.MainViewModel.getMultipleBoxesRewardsType (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainViewModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.MainViewModel.getSingleBoxRewardsType (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainViewModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.MainViewModel.getSubViewIDs (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainViewModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.MainViewModel.getSubViewIDsType (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainViewModel — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.MainViewModel.setSubViewIDs (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainViewModel — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.main_view.MainViewModel.home (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.main_view.MainViewModel — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.main_view.MainViewModel.multipleBoxesRewards (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.main_view.MainViewModel — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.main_view.MainViewModel.singleBoxRewards (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.main_view.MainViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.main_view.MainViewPresenters — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.MainViewPresenters._loadHome (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainViewPresenters — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.MainViewPresenters._loadMultipleBoxesRewards (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainViewPresenters — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.MainViewPresenters._loadSingleBoxRewards (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainViewPresenters — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.MainViewPresenters._makeLoadersMap (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainViewPresenters — INHERITS → gui.impl.lobby.lootbox_system.base.common.PresentersMap (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.main_view.MainView — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.MainView._MainView__addSubview (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainView — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.MainView._MainView__loadPendingSubviews (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainView — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.MainView._MainView__onResourcesLoadCompleted (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainView — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.MainView._MainView__showIntroIfNeeded (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainView — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.MainView._finalize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainView — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.MainView._getDefaultSubViewID (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainView — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.MainView._getEvents (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainView — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.MainView._getPresentersMap (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainView — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.MainView._onLoaded (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainView — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.MainView._onLoading (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainView — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.MainView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainView — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.MainView.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainView — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.MainView.switchToSubView (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.MainView — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.main_view.MainView.currentSubview (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.main_view.MainView — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.main_view.MainView.viewModel (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.main_view.MainView — INHERITS → gui.impl.lobby.lootbox_system.base.common.MainViewImpl (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.main_view.MainWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.main_view.PresentersMap — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.PresentersMap._PresentersMap__tryToLoadPresenter (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.PresentersMap — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.PresentersMap._makeLoadersMap (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.PresentersMap — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.PresentersMap.clear (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.PresentersMap — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.PresentersMap.get (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.PresentersMap — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.PresentersMap.itervalues (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.PresentersMap — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.main_view.SubViewID — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.main_view.ViewID — INHERITS → __builtin__.str (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.main_view.ViewID — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.main_view.Waiting — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.Waiting — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.Waiting.cancelCallback (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.Waiting — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.Waiting.close (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.Waiting — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.Waiting — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.Waiting.getWaiting (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.Waiting — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.Waiting.getWaitingView (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.Waiting — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.Waiting.hide (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.Waiting — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.Waiting.isOpened (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.Waiting — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.Waiting.isResumeLocked (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.Waiting — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.Waiting.isSuspended (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.Waiting — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.Waiting.isVisible (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.Waiting — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.Waiting.resume (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.Waiting — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.Waiting.rollback (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.Waiting — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.Waiting.show (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.Waiting — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.Waiting.snapshort (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.Waiting — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.Waiting.suspend (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.Waiting — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.main_view.WindowFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.main_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.WindowImpl._onClosed (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.WindowImpl._onMinimize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.WindowImpl.cascade (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.WindowImpl.center (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.WindowImpl — DECLARES_METHOD → gui.impl.lobby.lootbox_system.base.main_view.WindowImpl.move (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.main_view.WindowImpl — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.main_view.WindowImpl.area (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.main_view.WindowImpl — DECLARES_PROPERTY → gui.impl.lobby.lootbox_system.base.main_view.WindowImpl.windowModel (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.main_view.WindowImpl — INHERITS → frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.main_view.deque — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.main_view — EXPOSES_RUNTIME_INSTANCE → gui.lootbox_system.base.common._ViewsResolver (Instance found in module global namespace)
- gui.impl.lobby.lootbox_system.base.main_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:21:53Z | runtime_introspection | Read-only REPL inventory: 106 symbols and 103 relationships.
