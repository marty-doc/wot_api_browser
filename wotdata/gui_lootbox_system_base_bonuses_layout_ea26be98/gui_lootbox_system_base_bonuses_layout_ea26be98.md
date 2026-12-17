# gui.lootbox_system.base.bonuses_layout runtime API

- Module: gui.lootbox_system.base.bonuses_layout
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:25:41Z
- Symbols: 56
- Resources: 0

## Runtime symbols

### gui.lootbox_system.base.bonuses_layout

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "BonusRarity", 
    "BonusesHelper", 
    "BonusesLayout", 
    "BonusesLayoutAttrs", 
    "DEFAULT_EVENT_NAME", 
    "ILootBoxSystemController", 
    "ResMgr", 
    "_CONFIG_FILENAME", 
    "_DEFAULT_RARITY", 
    "_DEFAULT_SECTION_NAME", 
    "_DEFAULT_VISIBILITY", 
    "_LEAST_PRIORITY", 
    "_MAIN_SECTION_NAME", 
    "_logger", 
    "_mergeDicts", 
    "_parseOverride", 
    "_parseSectionValues", 
    "_parseSections", 
    "_xml", 
    "copy", 
    "dependency", 
    "functools", 
    "logging", 
    "mergeDicts"
  ]
}

### gui.lootbox_system.base.bonuses_layout.BonusRarity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "COMMON", 
    "EPIC", 
    "RARE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.lootbox_system.base.bonuses_layout.BonusesHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_BonusesHelper__getSubType", 
    "_BonusesHelper__getValue", 
    "_BonusesHelper__selectGetter", 
    "getParameter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.lootbox_system.base.bonuses_layout.BonusesHelper._BonusesHelper__getSubType

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout.BonusesHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/lootbox_system/base/bonuses_layout_helpers.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_layout.BonusesHelper._BonusesHelper__getValue

- Kind: method
- Signature: (cls, bonus, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout.BonusesHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "source"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/lootbox_system/base/bonuses_layout_helpers.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_layout.BonusesHelper._BonusesHelper__selectGetter

- Kind: method
- Signature: (bonus, getters, default)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout.BonusesHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "bonus", 
      "getters", 
      "default"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/lootbox_system/base/bonuses_layout_helpers.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_layout.BonusesHelper.getParameter

- Kind: method
- Signature: (cls, bonus, source, parameter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout.BonusesHelper", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "source", 
      "parameter"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/lootbox_system/base/bonuses_layout_helpers.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_layout.BonusesLayout

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_BonusesLayout__getParameter", 
    "_BonusesLayout__loadLayout", 
    "_BonusesLayout__lootBoxes", 
    "fini", 
    "getIsVisible", 
    "getPriority", 
    "getRarity", 
    "init", 
    "updateStorage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.lootbox_system.base.bonuses_layout.BonusesLayout._BonusesLayout__getParameter

- Kind: method
- Signature: (self, eventName, parameterType, default, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout.BonusesLayout", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "eventName", 
      "parameterType", 
      "default", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/lootbox_system/base/bonuses_layout.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_layout.BonusesLayout._BonusesLayout__loadLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout.BonusesLayout", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/lootbox_system/base/bonuses_layout.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_layout.BonusesLayout.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout.BonusesLayout", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/lootbox_system/base/bonuses_layout.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_layout.BonusesLayout.getIsVisible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout.BonusesLayout", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/lootbox_system/base/bonuses_layout.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_layout.BonusesLayout.getPriority

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout.BonusesLayout", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/lootbox_system/base/bonuses_layout.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_layout.BonusesLayout.getRarity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout.BonusesLayout", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventName", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/lootbox_system/base/bonuses_layout.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_layout.BonusesLayout.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout.BonusesLayout", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/lootbox_system/base/bonuses_layout.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_layout.BonusesLayout.updateStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout.BonusesLayout", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/lootbox_system/base/bonuses_layout.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_layout.BonusesLayoutAttrs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ID", 
    "MAIN", 
    "OVERRIDE", 
    "PRIORITY", 
    "RARITY", 
    "VISIBILITY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.lootbox_system.base.bonuses_layout.DEFAULT_EVENT_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController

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

### gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.eventNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController"
}

### gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.getActiveBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController", 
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

### gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.getActiveEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController", 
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

### gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.getActiveTime

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController", 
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

### gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.getBox

- Kind: method
- Signature: (self, eventName, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController", 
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

### gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.getBoxInfo

- Kind: method
- Signature: (self, boxID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController", 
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

### gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.getBoxInfoByCategory

- Kind: method
- Signature: (self, boxCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController", 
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

### gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.getBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController", 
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

### gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.getBoxesCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController", 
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

### gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.getBoxesCountToGuaranteed

- Kind: method
- Signature: (self, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController", 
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

### gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.getBoxesIDs

- Kind: method
- Signature: (self, boxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController", 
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

### gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.getBoxesInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController", 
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

### gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.getBoxesPriority

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController", 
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

### gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.getPendingRerollRewards

- Kind: method
- Signature: (self, eventName, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController", 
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

### gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.getSetting

- Kind: method
- Signature: (self, eventName, setting)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController", 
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

### gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.getStatistics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController", 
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

### gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.isActive

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController", 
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

### gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.isAvailable

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController", 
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

### gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.isEnabled

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController", 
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

### gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.isEnoughMoneyForReroll

- Kind: method
- Signature: (self, box)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController", 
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

### gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.isLootBoxesAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController"
}

### gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.mainEntryPoint

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController"
}

### gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.resetStatistics

- Kind: method
- Signature: (self, boxIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController", 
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

### gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.setSetting

- Kind: method
- Signature: (self, eventName, setting, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController", 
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

### gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.useStats

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController", 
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

### gui.lootbox_system.base.bonuses_layout._CONFIG_FILENAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.lootbox_system.base.bonuses_layout._DEFAULT_RARITY

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "__objclass__", 
      "type": "enum.EnumMeta"
    }, 
    {
      "name": "_value_", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "_name_", 
      "type": "__builtin__.str"
    }
  ], 
  "class": "gui.impl.gen.view_models.views.lobby.lootbox_system.bonus_model.BonusRarity"
}

### gui.lootbox_system.base.bonuses_layout._DEFAULT_SECTION_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.lootbox_system.base.bonuses_layout._DEFAULT_VISIBILITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.lootbox_system.base.bonuses_layout._LEAST_PRIORITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.lootbox_system.base.bonuses_layout._MAIN_SECTION_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.lootbox_system.base.bonuses_layout._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.lootbox_system.base.bonuses_layout._mergeDicts

- Kind: function
- Signature: (destination, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "destination", 
      "source"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/lootbox_system/base/bonuses_layout.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_layout._parseOverride

- Kind: function
- Signature: (storage, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "storage", 
      "section"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/lootbox_system/base/bonuses_layout.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_layout._parseSectionValues

- Kind: function
- Signature: (storage, name, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "storage", 
      "name", 
      "section"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/lootbox_system/base/bonuses_layout.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_layout._parseSections

- Kind: function
- Signature: (section, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "section", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/lootbox_system/base/bonuses_layout.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.lootbox_system.base.bonuses_layout.mergeDicts

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "destination", 
      "first", 
      "second"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/lootbox_system/base/bonuses_layout.py", 
    "first_line": 84, 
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

- gui.lootbox_system.base.bonuses_layout.BonusRarity — INHERITS → enum.Enum (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout.BonusesHelper — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout.BonusesHelper._BonusesHelper__getSubType (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout.BonusesHelper — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout.BonusesHelper._BonusesHelper__getValue (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout.BonusesHelper — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout.BonusesHelper._BonusesHelper__selectGetter (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout.BonusesHelper — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout.BonusesHelper.getParameter (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout.BonusesHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout.BonusesLayoutAttrs — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout.BonusesLayout — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout.BonusesLayout._BonusesLayout__getParameter (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout.BonusesLayout — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout.BonusesLayout._BonusesLayout__loadLayout (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout.BonusesLayout — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout.BonusesLayout.fini (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout.BonusesLayout — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout.BonusesLayout.getIsVisible (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout.BonusesLayout — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout.BonusesLayout.getPriority (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout.BonusesLayout — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout.BonusesLayout.getRarity (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout.BonusesLayout — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout.BonusesLayout.init (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout.BonusesLayout — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout.BonusesLayout.updateStorage (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout.BonusesLayout — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.getActiveBoxes (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.getActiveEvents (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.getActiveTime (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.getBox (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.getBoxInfo (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.getBoxInfoByCategory (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.getBoxes (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.getBoxesCount (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.getBoxesCountToGuaranteed (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.getBoxesIDs (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.getBoxesInfo (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.getBoxesPriority (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.getPendingRerollRewards (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.getSetting (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.getStatistics (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.isActive (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.isAvailable (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.isEnabled (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.isEnoughMoneyForReroll (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.resetStatistics (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.setSetting (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController — DECLARES_METHOD → gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.useStats (Runtime class dictionary)
- gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController — DECLARES_PROPERTY → gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.eventNames (Runtime property descriptor)
- gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController — DECLARES_PROPERTY → gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.isLootBoxesAvailable (Runtime property descriptor)
- gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController — DECLARES_PROPERTY → gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController.mainEntryPoint (Runtime property descriptor)
- gui.lootbox_system.base.bonuses_layout.ILootBoxSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.lootbox_system.base.bonuses_layout — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.lootbox_system.base.bonuses_layout — EXPOSES_RUNTIME_INSTANCE → gui.impl.gen.view_models.views.lobby.lootbox_system.bonus_model.BonusRarity (Instance found in module global namespace)
- gui.lootbox_system.base.bonuses_layout — IMPORTS → ResMgr (Runtime module namespace reference)
- gui.lootbox_system.base.bonuses_layout — IMPORTS → copy (Runtime module namespace reference)
- gui.lootbox_system.base.bonuses_layout — IMPORTS → functools (Runtime module namespace reference)
- gui.lootbox_system.base.bonuses_layout — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.lootbox_system.base.bonuses_layout — IMPORTS → items._xml (Runtime module namespace reference)
- gui.lootbox_system.base.bonuses_layout — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:25:41Z | runtime_introspection | Read-only REPL inventory: 56 symbols and 50 relationships.
