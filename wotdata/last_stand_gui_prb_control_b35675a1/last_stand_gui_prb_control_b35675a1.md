# last_stand.gui.prb_control runtime API

- Module: last_stand.gui.prb_control
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:01:22Z
- Symbols: 319
- Resources: 0

## Runtime symbols

### last_stand.gui.prb_control

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "DefaultVehicleAutoSearchHelper", 
    "ILSController", 
    "LSVehicleAutoSearchHelper", 
    "MAX_VEHICLE_LEVEL", 
    "MIN_VEHICLE_LEVEL", 
    "PREBATTLE_TYPE", 
    "REQ_CRITERIA", 
    "Vehicle", 
    "absolute_import", 
    "dependency", 
    "entities", 
    "typing", 
    "viewvalues"
  ]
}

### last_stand.gui.prb_control.DefaultVehicleAutoSearchHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getVehiclesLevelsChecker", 
    "itemsCache", 
    "platoonCtrl"
  ], 
  "bases": [
    "gui.prb_control.prb_helpers.IVehicleAutoSearchHelper"
  ]
}

### last_stand.gui.prb_control.DefaultVehicleAutoSearchHelper.getVehiclesLevelsChecker

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.DefaultVehicleAutoSearchHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/prb_helpers.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.ILSController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.prb_control.ILSController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.ILSController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.ILSController.getSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.ILSController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.ILSController.getVehiclesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.ILSController.getVehiclesCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.ILSController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.ILSController.isBattlesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.ILSController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.ILSController.isEventPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.ILSController.isHangar3dPointRewardVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.ILSController.isHangar3dPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.ILSController.isInfoPageEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.ILSController.isIntroVideoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.ILSController.isLootBoxEntryPointEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.ILSController.isMetaInfoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.ILSController.isParallaxEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.ILSController.isPromoScreenEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.ILSController.lootBoxesEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.ILSController"
}

### last_stand.gui.prb_control.ILSController.openHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.ILSController.selectBattle

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.prb_control.ILSController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.ILSController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/skeletons/ls_controller.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.LSVehicleAutoSearchHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_LSVehicleAutoSearchHelper__lsCtrl", 
    "getVehiclesLevelsChecker"
  ], 
  "bases": [
    "gui.prb_control.prb_helpers.DefaultVehicleAutoSearchHelper"
  ]
}

### last_stand.gui.prb_control.LSVehicleAutoSearchHelper.getVehiclesLevelsChecker

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.LSVehicleAutoSearchHelper", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/prb_control/__init__.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.MAX_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### last_stand.gui.prb_control.MIN_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### last_stand.gui.prb_control.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "LAST_STAND", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.PREBATTLE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### last_stand.gui.prb_control.REQ_CRITERIA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.prb_control.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "predicate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 350, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "innationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemsList"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "nationIDs"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.list>"
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.REQ_CRITERIA", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemsTypeID", 
      "condition"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/ItemsRequester.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 340, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

### last_stand.gui.prb_control.Vehicle._Vehicle__calcMinMaxRentDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle._Vehicle__calcSellPrice

- Kind: method
- Signature: (self, proxy, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "price"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2874, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle._Vehicle__createModules

- Kind: method
- Signature: (self, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle._Vehicle__getCrewSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle._Vehicle__getCustomOutfitComponent

- Kind: method
- Signature: (self, proxy, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle._Vehicle__getEmptyOutfitComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle._Vehicle__getOutfit

- Kind: method
- Signature: (self, component, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "vehicleCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle._Vehicle__getRentableState

- Kind: method
- Signature: (self, state, isCurrentPlayer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isCurrentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle._Vehicle__getStateLevel

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle._Vehicle__hasModulesToSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle._Vehicle__initAnchors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle._Vehicle__prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle._buildCrew

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "crew", 
      "proxy", 
      "fromBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle._calcDefaultSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle._calcSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 862, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2854, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 868, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "expanded"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle._mayPurchase

- Kind: method
- Signature: (self, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "price", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle._parseCompDescr

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 896, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle._parserOptDevs

- Kind: method
- Signature: (cls, layoutList, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "layoutList", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2867, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.activeInNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.ammoMaxSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.ammoMinSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.battleAbilities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.battleBoosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.calcCrewBonuses

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "crew", 
      "proxy", 
      "fromBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.canNotBeSold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.canSell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.canTradeIn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.canTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.checkUndamagedState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isCurrnentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.clanLock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.clearCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.clearPostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.compactDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.consumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.copyCrew

- Kind: method
- Signature: (self, otherVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "otherVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.createAppliedOutfits

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.crew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.crewIndices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.currentSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.discountPercentage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.engine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.fuelTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.getAllNationGroupVehs

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.getAnchorBySlotId

- Kind: method
- Signature: (self, slotType, areaId, regionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotType", 
      "areaId", 
      "regionIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.getAnchors

- Kind: method
- Signature: (self, slotType, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotType", 
      "areaId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.getAnyOutfitSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.getAutoUnlockedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.getAutoUnlockedItemsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.getBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.getBuiltInEquipmentIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.getC11nItemNoveltyCounter

- Kind: method
- Signature: (self, proxy, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "item"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.getC11nItemsNoveltyCounter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "proxy", 
      "itemTypes", 
      "season", 
      "itemFilter"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.getCrewBySkillLevels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "self", 
      "defRoleLevel", 
      "skillsByIdxs", 
      "levelByIdxs", 
      "nativeVehsByIdxs", 
      "activateBrotherhood", 
      "skillLevelsByIdxs", 
      "skillsEfficiencyByIdxs", 
      "rolesBonusSkills", 
      "bonusSkillsLevels"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "", 
      "False", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.getCrewWithSkills

- Kind: method
- Signature: (self, skillNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillNames"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.getCrewWithoutAllSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.getCrewWithoutSelectedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillNames"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.getCrystalsEarnedInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.getCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.getDisclaimerTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.getDisclaimerUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.getEliteStatusProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1005, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.getExtraIconInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 950, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehDescr", 
      "withOverrides"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.getNewC11nItems

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.getOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.getOutfitComponent

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.getPerfectCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.getPersonalDiscountPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.getRentPackage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.getRentPackageActionPrc

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.getRentPackagesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "360x270"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 977, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.getSimilarCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isCurrentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1588, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.getTankmanBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.getTankmanIDBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.getUnlockDescrByIntCD

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.getUnlocksDescr

- Kind: method
- Signature: (self, unlockIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.getUnlocksDescrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24675, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.getVehicleMechanicItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.groupIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.hasBattleTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.hasBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.hasConsumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.hasCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.hasDisclaimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.hasLimitedRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.hasLockMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.hasModulesToSelect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.hasNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.hasOptionalDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.hasOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.hasOutfitWithItems

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.hasRentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.hasRestoreCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.hasShells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.hasStyle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "styleId", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "8"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.hasTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.health

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.iconContour

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.iconSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.iconUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.iconUniqueLight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.ignoreRoleIncompatibility

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.initCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.installPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "customState", 
      "ignoreDisabled", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.installPostProgressionItem

- Kind: method
- Signature: (self, postProgressionItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "postProgressionItem"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isAmmoCanSwitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isAmmoEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isAmmoFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isAmmoFullInSetups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setupIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.isAmmoNotFullInSetups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isAutoBattleBoosterEquip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.isAutoEquip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isAutoEquipFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.isAutoLoad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isAutoLoadFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.isAutoRentStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isAutoRepair

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isAutoReturn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isAwaitingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isBroken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isCollectible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isCrewFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isCrewFullyTrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isCrewHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isCrewLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isCustomStateSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1652, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.isCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isDisabledForBuy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isDisabledInPremIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isDisabledInRoaming

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isEarnCrystals

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isEpicActionVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isEquipmentLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isExcludedFromSandbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isExternalRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isFavorite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isForbiddenToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2831, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.isFreeExchange

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isFreeXpReserve

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isFullyElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isGroupReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.isInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isInPrebattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isInUnit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isInfiniteRotationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isModeHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isNationChangeAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isObserver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isOnlyForBattleRoyaleBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isOnlyForClanWarsBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isOnlyForComp7Battles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isOnlyForEpicBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isOnlyForEventBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isOnlyForMapsTrainingBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isOptionalDevicesLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isOutfitLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isPostProgressionActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isPostProgressionExists

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isPremiumIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isPreviewAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.isProgressionDecalsOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isPurchased

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isReadyToFight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isReadyToPrebattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "checkForRent"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2007, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.isReadyToTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isRecentlyRestored

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.isRentAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isRentPromotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isRestoreAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.isRestorePossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.isRoleSlotActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isRoleSlotExists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "externalState"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.isRotationApplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.isRotationGroupLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isSecret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isSelected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isSetupSwitchActive

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isStorageHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isTelecom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isTelecomDealOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isTelecomRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isTradeInAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isTradeOffAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isUnrecoverable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isUnsuitableToQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isWotPlus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.isXPToTman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.lastCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.lock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.maxRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.mayRent

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.mayRestore

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.mayRestoreWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "money", 
      "exchangeRate"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.minRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.minRentPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.miscAttrs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.modelState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.modules

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.optDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.outfits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.postProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.postProgressionAvailability

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockOnly"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.radio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.removeOutfitForSeason

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.rentCompensation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.rentExpiryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.rentExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.rentLeftBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.rentLeftTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.rentLeftWins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.rentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.rentalIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.rentalIsOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.repairCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.restorePrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.roleActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.roleActionsLabels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.roleLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.rotationBattlesLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.rotationGroupIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.rotationGroupNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.searchableShortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.searchableUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.setCustomOutfit

- Kind: method
- Signature: (self, season, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "season", 
      "outfit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.setCustomState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.setOutfits

- Kind: method
- Signature: (self, fromVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fromVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.prb_control.Vehicle.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.setupLayouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.shells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.shortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.tradeInBuyPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.tradeOffPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.tradeOffPriceFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.typeBigIconResource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.typeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.typeOfLockingArena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.typeUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.unlockedBy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.Vehicle.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.Vehicle"
}

### last_stand.gui.prb_control.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.prb_control.DefaultVehicleAutoSearchHelper — DECLARES_METHOD → last_stand.gui.prb_control.DefaultVehicleAutoSearchHelper.getVehiclesLevelsChecker (Runtime class dictionary)
- last_stand.gui.prb_control.DefaultVehicleAutoSearchHelper — INHERITS → gui.prb_control.prb_helpers.IVehicleAutoSearchHelper (Runtime class __bases__)
- last_stand.gui.prb_control.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.prb_control.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.prb_control.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.prb_control.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.prb_control.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.prb_control.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.prb_control.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.prb_control.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.prb_control.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.prb_control.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.prb_control.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.prb_control.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.prb_control.ILSController — DECLARES_PROPERTY → last_stand.gui.prb_control.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.prb_control.ILSController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.prb_control.LSVehicleAutoSearchHelper — DECLARES_METHOD → last_stand.gui.prb_control.LSVehicleAutoSearchHelper.getVehiclesLevelsChecker (Runtime class dictionary)
- last_stand.gui.prb_control.LSVehicleAutoSearchHelper — INHERITS → gui.prb_control.prb_helpers.DefaultVehicleAutoSearchHelper (Runtime class __bases__)
- last_stand.gui.prb_control.PREBATTLE_TYPE — INHERITS → constants.PREBATTLE_TYPE (Runtime class __bases__)
- last_stand.gui.prb_control.PREBATTLE_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.gui.prb_control.REQ_CRITERIA — DECLARES_METHOD → last_stand.gui.prb_control.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- last_stand.gui.prb_control.REQ_CRITERIA — DECLARES_METHOD → last_stand.gui.prb_control.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- last_stand.gui.prb_control.REQ_CRITERIA — DECLARES_METHOD → last_stand.gui.prb_control.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- last_stand.gui.prb_control.REQ_CRITERIA — DECLARES_METHOD → last_stand.gui.prb_control.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- last_stand.gui.prb_control.REQ_CRITERIA — DECLARES_METHOD → last_stand.gui.prb_control.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- last_stand.gui.prb_control.REQ_CRITERIA — DECLARES_METHOD → last_stand.gui.prb_control.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- last_stand.gui.prb_control.REQ_CRITERIA — DECLARES_METHOD → last_stand.gui.prb_control.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- last_stand.gui.prb_control.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle._Vehicle__createModules (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle._buildCrew (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle._calcSellPrice (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle._compare (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle._getDescriptor (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle._getShortInfo (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle._mayPurchase (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle._parseCompDescr (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle._parserOptDevs (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle._sortByType (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.calcCrewBonuses (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.checkUndamagedState (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.clearCustomState (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.clearPostProgression (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.copyCrew (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.createAppliedOutfits (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.getAnchors (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.getBonusCamo (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.getCrewWithSkills (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.getCustomState (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.getDisclaimerTag (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.getExtraIconInfo (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.getGUIEmblemID (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.getMechanics (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.getNewC11nItems (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.getOutfit (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.getOutfitComponent (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.getPerfectCrew (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.getRentPackage (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.getShopIcon (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.getSimilarCrew (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.getState (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.getUnlocksDescr (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.hasBonusCamo (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.hasDisclaimer (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.hasLimitedRestore (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.hasLockMode (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.hasOutfit (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.hasStyle (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.initCrew (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.installPostProgression (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.installPostProgressionItem (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.isAutoEquipFull (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.isAutoLoadFull (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.isCustomStateSet (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.isGroupReady (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.isPreviewAllowed (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.isRecentlyRestored (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.isRestoreAvailable (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.isRestorePossible (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.isRoleSlotExists (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.isRotationApplied (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.mayPurchase (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.mayRent (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.mayRestore (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.postProgressionAvailability (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.setCustomOutfit (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.setCustomState (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_METHOD → last_stand.gui.prb_control.Vehicle.setOutfits (Runtime class dictionary)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.activeInNationGroup (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.ammoMaxSize (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.ammoMinSize (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.battleAbilities (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.battleBoosters (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.bonuses (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.buyPrices (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.canNotBeSold (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.canSell (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.canTradeIn (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.canTradeOff (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.chassis (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.clanLock (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.compactDescr (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.consumables (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.crew (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.crewIndices (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.currentSeasonRent (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.dailyXPFactor (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.discountPercentage (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.engine (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.fuelTank (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.fullDescription (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.groupIDs (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.gun (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.hasBattleTurrets (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.hasConsumables (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.hasCrew (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.hasModulesToSelect (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.hasNationGroup (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.hasOptionalDevices (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.hasRentPackages (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.hasShells (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.hasTurrets (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.health (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.icon (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.iconContour (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.iconSmall (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.iconUnique (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.iconUniqueLight (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.invID (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isAlive (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isAmmoEmpty (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isAmmoFull (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isAutoEquip (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isAutoLoad (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isAutoRentStyle (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isAutoRepair (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isAutoReturn (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isAwaitingBattle (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isBroken (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isCollectible (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isCrewFull (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isCrewHidden (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isCrewLocked (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isDisabled (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isDisabledForBuy (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isEarnCrystals (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isElite (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isEquipmentLocked (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isEvent (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isExternalRent (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isFavorite (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isFreeExchange (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isFreeXpReserve (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isFullyElite (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isInBattle (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isInPrebattle (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isInUnit (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isLocked (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isModeHidden (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isObserver (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isOutfitLocked (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isPostProgressionActive (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isPostProgressionExists (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isPremium (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isPremiumIGR (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isPurchased (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isReadyToFight (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isRentAvailable (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isRentPromotion (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isRentable (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isRented (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isRoleSlotActive (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isScout (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isSeasonRent (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isSecret (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isSelected (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isSpecial (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isStorageHidden (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isTelecom (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isTelecomDealOver (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isTelecomRent (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isTradeInAvailable (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isUnique (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isUnrecoverable (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isWheeledTech (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isWotPlus (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.isXPToTman (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.lastCrew (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.level (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.lock (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.longUserName (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.maxRentDuration (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.minRentDuration (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.minRentPrice (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.miscAttrs (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.modelState (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.modules (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.name (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.optDevices (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.outfits (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.postProgression (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.radio (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.rentCompensation (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.rentExpiryState (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.rentExpiryTime (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.rentLeftBattles (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.rentLeftTime (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.rentLeftWins (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.rentPackages (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.rentalIsActive (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.rentalIsOver (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.repairCost (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.restorePrice (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.role (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.roleActions (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.roleActionsLabels (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.roleLabel (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.rotationGroupIdx (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.rotationGroupNum (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.searchableShortUserName (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.searchableUserName (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.settings (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.setupLayouts (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.shells (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.shortUserName (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.tags (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.tradeOffPrice (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.turret (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.type (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.typeBigIconResource (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.typeDescr (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.typeOfLockingArena (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.typeUserName (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.unlockedBy (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.userName (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — DECLARES_PROPERTY → last_stand.gui.prb_control.Vehicle.xp (Runtime property descriptor)
- last_stand.gui.prb_control.Vehicle — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- last_stand.gui.prb_control — IMPORTS → helpers.dependency (Runtime module namespace reference)
- last_stand.gui.prb_control — IMPORTS → last_stand.gui.prb_control.entities (Runtime module namespace reference)
- last_stand.gui.prb_control — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:01:22Z | runtime_introspection | Read-only REPL inventory: 319 symbols and 319 relationships.
