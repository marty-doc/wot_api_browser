# web.web_client_api.loot_boxes_system runtime API

- Module: web.web_client_api.loot_boxes_system
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:15:31Z
- Symbols: 175
- Resources: 0

## Runtime symbols

### web.web_client_api.loot_boxes_system

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "AWARDS_SIZES", 
    "Field", 
    "IGuiLoader", 
    "IItemsCache", 
    "ILootBoxSystemController", 
    "ItemPackType", 
    "ItemPackTypeGroup", 
    "LootBoxSystemWebApi", 
    "RES_ICONS", 
    "ViewID", 
    "Views", 
    "ViewsIDs", 
    "W2CSchema", 
    "WebCommandException", 
    "_LootBoxInfo", 
    "_ShowInfoSchema", 
    "_ShowViewSchema", 
    "_isValidViewID", 
    "absolute_import", 
    "basestring", 
    "dependency", 
    "mergeNeededBonuses", 
    "processCompensationsWithLootbox", 
    "sanitizeResPath", 
    "viewitems", 
    "w2c", 
    "w2capi"
  ]
}

### web.web_client_api.loot_boxes_system.AWARDS_SIZES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BIG", 
    "S232X174", 
    "SMALL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### web.web_client_api.loot_boxes_system.Field

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.loot_boxes_system.Field.hasType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.Field", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.Field.hasValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.Field", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.loot_boxes_system.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.loot_boxes_system.IGuiLoader"
}

### web.web_client_api.loot_boxes_system.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.loot_boxes_system.IGuiLoader"
}

### web.web_client_api.loot_boxes_system.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.loot_boxes_system.IGuiLoader"
}

### web.web_client_api.loot_boxes_system.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.loot_boxes_system.IGuiLoader"
}

### web.web_client_api.loot_boxes_system.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.loot_boxes_system.IGuiLoader"
}

### web.web_client_api.loot_boxes_system.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.loot_boxes_system.IGuiLoader"
}

### web.web_client_api.loot_boxes_system.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.loot_boxes_system.IGuiLoader"
}

### web.web_client_api.loot_boxes_system.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.loot_boxes_system.IGuiLoader"
}

### web.web_client_api.loot_boxes_system.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.loot_boxes_system.IGuiLoader"
}

### web.web_client_api.loot_boxes_system.IItemsCache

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

### web.web_client_api.loot_boxes_system.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.loot_boxes_system.IItemsCache"
}

### web.web_client_api.loot_boxes_system.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.IItemsCache", 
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

### web.web_client_api.loot_boxes_system.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.IItemsCache", 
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

### web.web_client_api.loot_boxes_system.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.loot_boxes_system.IItemsCache"
}

### web.web_client_api.loot_boxes_system.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.IItemsCache", 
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

### web.web_client_api.loot_boxes_system.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.IItemsCache", 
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

### web.web_client_api.loot_boxes_system.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.loot_boxes_system.IItemsCache"
}

### web.web_client_api.loot_boxes_system.ILootBoxSystemController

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

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.eventNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController"
}

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.getActiveBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController", 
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

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.getActiveEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController", 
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

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.getActiveTime

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController", 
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

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.getBox

- Kind: method
- Signature: (self, eventName, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController", 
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

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.getBoxInfo

- Kind: method
- Signature: (self, boxID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController", 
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

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.getBoxInfoByCategory

- Kind: method
- Signature: (self, boxCategory)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController", 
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

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.getBoxes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController", 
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

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.getBoxesCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController", 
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

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.getBoxesCountToGuaranteed

- Kind: method
- Signature: (self, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController", 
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

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.getBoxesIDs

- Kind: method
- Signature: (self, boxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController", 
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

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.getBoxesInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController", 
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

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.getBoxesPriority

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController", 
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

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.getPendingRerollRewards

- Kind: method
- Signature: (self, eventName, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController", 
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

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.getSetting

- Kind: method
- Signature: (self, eventName, setting)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController", 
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

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.getStatistics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController", 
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

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.isActive

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController", 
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

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.isAvailable

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController", 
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

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.isEnabled

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController", 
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

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.isEnoughMoneyForReroll

- Kind: method
- Signature: (self, box)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController", 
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

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.isLootBoxesAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController"
}

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.mainEntryPoint

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController"
}

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.resetStatistics

- Kind: method
- Signature: (self, boxIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController", 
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

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.setSetting

- Kind: method
- Signature: (self, eventName, setting, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController", 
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

### web.web_client_api.loot_boxes_system.ILootBoxSystemController.useStats

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.ILootBoxSystemController", 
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

### web.web_client_api.loot_boxes_system.ItemPackType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 90, 
  "attribute_names": [
    "ACHIEVEMENT", 
    "ATTACHMENT", 
    "BADGE", 
    "BLUEPRINT", 
    "BLUEPRINT_ANY", 
    "BLUEPRINT_INTELEGENCE_DATA", 
    "BLUEPRINT_NATIONAL", 
    "BLUEPRINT_NATIONAL_ANY", 
    "BLUEPRINT_NATIONAL_RANDOM", 
    "CAMOUFLAGE_ALL", 
    "CAMOUFLAGE_DESERT", 
    "CAMOUFLAGE_SUMMER", 
    "CAMOUFLAGE_WINTER", 
    "CREW_100", 
    "CREW_50", 
    "CREW_75", 
    "CREW_BOOK", 
    "CREW_BOOK_BROCHURE", 
    "CREW_BOOK_BROCHURE_RANDOM", 
    "CREW_BOOK_CREW_BOOK", 
    "CREW_BOOK_GUIDE", 
    "CREW_BOOK_GUIDE_RANDOM", 
    "CREW_BOOK_MANUAL_RANDOM", 
    "CREW_BOOK_PERSONAL_BOOK", 
    "CREW_BOOK_RANDOM", 
    "CREW_BOOK_UNIVERSAL_BOOK", 
    "CREW_BOOK_UNIVERSAL_BROCHURE", 
    "CREW_BOOK_UNIVERSAL_GUIDE", 
    "CREW_BUNDLE", 
    "CREW_CUSTOM", 
    "CUSTOM_BATTLE_PASS_POINTS", 
    "CUSTOM_BPCOIN", 
    "CUSTOM_CREDITS", 
    "CUSTOM_CREW_100", 
    "CUSTOM_CRYSTAL", 
    "CUSTOM_EQUIP_COIN", 
    "CUSTOM_EQUIP_COIN_EXTERNAL", 
    "CUSTOM_EVENT_COIN", 
    "CUSTOM_EVENT_COIN_EXTERNAL", 
    "CUSTOM_FREE_XP", 
    "CUSTOM_GOLD", 
    "CUSTOM_PREMIUM", 
    "CUSTOM_PREMIUM_PLUS", 
    "CUSTOM_REFERRAL_CREW", 
    "CUSTOM_SEVERAL_SLOTS", 
    "CUSTOM_SLOT", 
    "CUSTOM_SUPPLY_POINT", 
    "CUSTOM_X3_CREW_BONUS", 
    "CUSTOM_X5_BATTLE_BONUS", 
    "DECAL_1", 
    "DECAL_2", 
    "DEMOUNT_KIT", 
    "DEMOUNT_KITS", 
    "FRONTLINE_TOKEN", 
    "GOODIE_CREDITS", 
    "GOODIE_CREW_EXPERIENCE", 
    "GOODIE_EXPERIENCE", 
    "GOODIE_FREE_AND_CREW_EXPERIENCE", 
    "GOODIE_FREE_EXPERIENCE", 
    "GOODIE_FRONTLINE_EXPERIENCE", 
    "GOODIE_GOLD", 
    "GOODIE_RECERTIFICATIONFORM", 
    "ITEM_CREW_SKIN", 
    "ITEM_DEVICE", 
    "ITEM_EQUIPMENT", 
    "ITEM_SHELL", 
    "MODIFICATION", 
    "OFFER", 
    "OFFER_BATTLE_BOOSTER", 
    "OFFER_BROCHURE", 
    "PAINT_ALL", 
    "PAINT_DESERT", 
    "PAINT_SUMMER", 
    "PAINT_WINTER", 
    "PERSONAL_NUMBER", 
    "PLAYER_BADGE", 
    "PROJECTION_DECAL", 
    "REFERRAL_AWARDS", 
    "REFERRAL_BADGE", 
    "SINGLE_ACHIEVEMENTS", 
    "STYLE", 
    "TMAN_TOKEN", 
    "TOKEN", 
    "TRADE_IN_INFO", 
    "VEHICLE", 
    "VEHICLE_AT_SPG", 
    "VEHICLE_HEAVY", 
    "VEHICLE_LIGHT", 
    "VEHICLE_MEDIUM", 
    "VEHICLE_SPG"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### web.web_client_api.loot_boxes_system.ItemPackTypeGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "CREW", 
    "CREW_BOOKS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DECAL", 
    "DISCOUNT", 
    "GOODIE", 
    "ITEM", 
    "MODIFICATION", 
    "OFFER", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "STYLE", 
    "TMAN_TOKEN", 
    "TOKEN", 
    "TRADE_IN", 
    "VEHICLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### web.web_client_api.loot_boxes_system.LootBoxSystemWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_LootBoxSystemWebApi__addBonusesInfo", 
    "_LootBoxSystemWebApi__guiLoader", 
    "_LootBoxSystemWebApi__isExistingBonus", 
    "_LootBoxSystemWebApi__itemsCache", 
    "_LootBoxSystemWebApi__lootBoxes", 
    "getHandlers", 
    "getLootBoxInfo", 
    "showBox", 
    "showInfoPage", 
    "w2c_name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.loot_boxes_system.LootBoxSystemWebApi._LootBoxSystemWebApi__addBonusesInfo

- Kind: method
- Signature: (self, slotsInfo, eventName, fullInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.LootBoxSystemWebApi", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotsInfo", 
      "eventName", 
      "fullInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/loot_boxes_system/__init__.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.LootBoxSystemWebApi._LootBoxSystemWebApi__isExistingBonus

- Kind: method
- Signature: (bonusEntry, bonuses, fullInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.LootBoxSystemWebApi", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "bonusEntry", 
      "bonuses", 
      "fullInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/loot_boxes_system/__init__.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.LootBoxSystemWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.LootBoxSystemWebApi", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "api"
    ], 
    "code_flags": 16403, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 454, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.LootBoxSystemWebApi.getLootBoxInfo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.LootBoxSystemWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.loot_boxes_system.LootBoxSystemWebApi.showBox

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.LootBoxSystemWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.loot_boxes_system.LootBoxSystemWebApi.showInfoPage

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.LootBoxSystemWebApi", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/uniprof/regions.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29813, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACH

### web.web_client_api.loot_boxes_system.RES_ICONS.boosterBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45813, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.boosterIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45803, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.boosterQualitySourcePath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45843, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.boosterTTBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45833, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.get128ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.get128DecorConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45983, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.get90ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45963, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getAlliance17x19Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getAlliance32x32Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getAlliance32x32InactiveIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getAlliance54x54Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getAllianceGoldIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getAllianceIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getAwardBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45993, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getAwardsCarouselIcon

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45893, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getBadgeHighlightIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45953, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45943, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getBadgeStripIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46003, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getBlueprintFragment

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "iconName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46653, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getBlueprintTooltipLayout

- Kind: method
- Signature: (cls, totalParts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "totalParts"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46643, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getBonusHighlight

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getBonusOverlay

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getBusterSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getColorSettingsFilterImage

- Kind: method
- Signature: (cls, filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "filterName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46573, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getContactStatusIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45933, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getCrewBookIcon

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "iconName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getCustomActionImage

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "itemTypeName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getCustomizationIcon

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46603, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getDefaultLeagueIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getEpicAchievementIcon

- Kind: method
- Signature: (cls, size, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Kind: method
- Signature: (cls, tipNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "tipNum"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardBadgesGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "groupNumber"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardBattleNum

- Kind: method
- Signature: (cls, cardinality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "cardinality"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardBg

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46463, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "groupNumber"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardIcon

- Kind: method
- Signature: (cls, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "icon"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardNationFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardNationTankFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardPlace

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "number"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardRating

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardSignificative

- Kind: method
- Signature: (cls, param, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "param", 
      "method"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardTank

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehicle"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardVehicleClass

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46413, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardVehicleLevel

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getExchangeRateBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "name"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getFilterLevel

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getFilterNation

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getFilterVehicleType

- Kind: method
- Signature: (cls, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "vehType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46403, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getFreesSheetImg

- Kind: method
- Signature: (cls, branchID, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "branchID", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46313, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getItemBonus16x16

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46513, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getItemBonus42x42

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonusType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getLevelIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46613, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getLootBoxBonusIcon

- Kind: method
- Signature: (cls, size, lootBoxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "lootBoxType"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45913, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getMapPath

- Kind: method
- Signature: (cls, geometryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "geometryName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46053, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getMasteryLevel

- Kind: method
- Signature: (cls, masteryLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "masteryLevel"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46673, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getNationEmblemIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getParamsTooltipIcon

- Kind: method
- Signature: (cls, iconType, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "iconType", 
      "iconName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46553, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getPawnedSheetImg

- Kind: method
- Signature: (cls, branchID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "branchID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getPersonalMissionOperation

- Kind: method
- Signature: (cls, id, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "id", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getPersonalMissionOperationImage

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getPersonalMissionOperationState

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getPersonalMissionOperationTile

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getPersonalMissionVehicleAwardImage

- Kind: method
- Signature: (cls, size, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getPersonalMissionVehicleImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getPersonalMissionVehiclePathsImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getPersonalMissionVehicleSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "id"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getPrebattleConditionIcon

- Kind: method
- Signature: (cls, conditionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "conditionName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getPremiumBonusesSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "size", 
      "type", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46073, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getQuestDecoration

- Kind: method
- Signature: (cls, decorationId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "decorationId"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46043, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getRentVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46093, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getResource

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "style"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46023, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getSeasonBGImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46583, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getSeasonImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getSeasonShineImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "season"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46593, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getSpecialIcon

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46633, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getTokenImage

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "style"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46013, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getTokenUndefinedImage

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46033, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getTooltipFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46663, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getTradeInNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "nation"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46683, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getUniqueVehicleAwardIcon

- Kind: method
- Signature: (cls, size, vehName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "size", 
      "vehName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "size"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getVehicleTypeBigIcon

- Kind: method
- Signature: (cls, type, isElite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "type", 
      "isElite"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45783, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.getVehicleTypeVPanelIconPath

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "type"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.hasPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "size", 
      "type", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 46703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.maps_icons_battleloading_tips

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45733, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.maps_icons_quests_tiles

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.maps_icons_vehicletypes_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45753, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45763, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.maps_icons_vehicletypes_gold

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.pingStatusIcon

- Kind: method
- Signature: (cls, status, color_blind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "status", 
      "color_blind"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.questsStateIconOutline

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.vehicleTypeInactiveOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45883, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.vehicleTypeOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45863, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.RES_ICONS.vehicleTypeSilverOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.loot_boxes_system.RES_ICONS", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key0"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/locale/RES_ICONS.py", 
    "first_line": 45873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.ViewID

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

### web.web_client_api.loot_boxes_system.Views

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

### web.web_client_api.loot_boxes_system.ViewsIDs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "OVERLAY", 
    "SHOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.loot_boxes_system.W2CSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

### web.web_client_api.loot_boxes_system.WebCommandException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### web.web_client_api.loot_boxes_system._LootBoxInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "full_info", 
    "id"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.loot_boxes_system._ShowInfoSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "box_id", 
    "view_id"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.loot_boxes_system._ShowViewSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "id", 
    "view_id"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.loot_boxes_system._isValidViewID

- Kind: function
- Signature: (_, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "_", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/loot_boxes_system/__init__.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.basestring

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Type basestring cannot be instantiated; it is the base for str and unicode.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.loot_boxes_system.mergeNeededBonuses

- Kind: function
- Signature: (bonuses, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bonuses", 
      "eventName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/lootbox_system/base/bonuses_packers.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.processCompensationsWithLootbox

- Kind: function
- Signature: (bonuses, eventName, showLootboxCompensation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "bonuses", 
      "eventName", 
      "showLootboxCompensation"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/lootbox_system/base/bonuses_packers.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.sanitizeResPath

- Kind: function
- Signature: (relPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "relPath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/web/web_client_api/common.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.viewitems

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
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### web.web_client_api.loot_boxes_system.w2c

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "schema", 
      "name", 
      "finiHandlerName"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 515, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### web.web_client_api.loot_boxes_system.w2capi

- Kind: function
- Signature: (name=, key=, finiHandlerName=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "name", 
      "key", 
      "finiHandlerName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/web/web_client_api/__init__.py", 
    "first_line": 383, 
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

- web.web_client_api.loot_boxes_system.AWARDS_SIZES — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.web_client_api.loot_boxes_system.Field — DECLARES_METHOD → web.web_client_api.loot_boxes_system.Field.hasType (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.Field — DECLARES_METHOD → web.web_client_api.loot_boxes_system.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.Field — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.loot_boxes_system.IGuiLoader — DECLARES_METHOD → web.web_client_api.loot_boxes_system.IGuiLoader.fini (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.IGuiLoader — DECLARES_METHOD → web.web_client_api.loot_boxes_system.IGuiLoader.init (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.IGuiLoader — DECLARES_PROPERTY → web.web_client_api.loot_boxes_system.IGuiLoader.entitiesFactory (Runtime property descriptor)
- web.web_client_api.loot_boxes_system.IGuiLoader — DECLARES_PROPERTY → web.web_client_api.loot_boxes_system.IGuiLoader.formatters (Runtime property descriptor)
- web.web_client_api.loot_boxes_system.IGuiLoader — DECLARES_PROPERTY → web.web_client_api.loot_boxes_system.IGuiLoader.layoutManager (Runtime property descriptor)
- web.web_client_api.loot_boxes_system.IGuiLoader — DECLARES_PROPERTY → web.web_client_api.loot_boxes_system.IGuiLoader.resourceManager (Runtime property descriptor)
- web.web_client_api.loot_boxes_system.IGuiLoader — DECLARES_PROPERTY → web.web_client_api.loot_boxes_system.IGuiLoader.scale (Runtime property descriptor)
- web.web_client_api.loot_boxes_system.IGuiLoader — DECLARES_PROPERTY → web.web_client_api.loot_boxes_system.IGuiLoader.systemLocale (Runtime property descriptor)
- web.web_client_api.loot_boxes_system.IGuiLoader — DECLARES_PROPERTY → web.web_client_api.loot_boxes_system.IGuiLoader.tutorial (Runtime property descriptor)
- web.web_client_api.loot_boxes_system.IGuiLoader — DECLARES_PROPERTY → web.web_client_api.loot_boxes_system.IGuiLoader.uiLogger (Runtime property descriptor)
- web.web_client_api.loot_boxes_system.IGuiLoader — DECLARES_PROPERTY → web.web_client_api.loot_boxes_system.IGuiLoader.windowsManager (Runtime property descriptor)
- web.web_client_api.loot_boxes_system.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.loot_boxes_system.IItemsCache — DECLARES_METHOD → web.web_client_api.loot_boxes_system.IItemsCache.fini (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.IItemsCache — DECLARES_METHOD → web.web_client_api.loot_boxes_system.IItemsCache.init (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.IItemsCache — DECLARES_METHOD → web.web_client_api.loot_boxes_system.IItemsCache.onDisconnected (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.IItemsCache — DECLARES_METHOD → web.web_client_api.loot_boxes_system.IItemsCache.update (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.IItemsCache — DECLARES_PROPERTY → web.web_client_api.loot_boxes_system.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- web.web_client_api.loot_boxes_system.IItemsCache — DECLARES_PROPERTY → web.web_client_api.loot_boxes_system.IItemsCache.items (Runtime property descriptor)
- web.web_client_api.loot_boxes_system.IItemsCache — DECLARES_PROPERTY → web.web_client_api.loot_boxes_system.IItemsCache.waitForSync (Runtime property descriptor)
- web.web_client_api.loot_boxes_system.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController — DECLARES_METHOD → web.web_client_api.loot_boxes_system.ILootBoxSystemController.getActiveBoxes (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController — DECLARES_METHOD → web.web_client_api.loot_boxes_system.ILootBoxSystemController.getActiveEvents (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController — DECLARES_METHOD → web.web_client_api.loot_boxes_system.ILootBoxSystemController.getActiveTime (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController — DECLARES_METHOD → web.web_client_api.loot_boxes_system.ILootBoxSystemController.getBox (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController — DECLARES_METHOD → web.web_client_api.loot_boxes_system.ILootBoxSystemController.getBoxInfo (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController — DECLARES_METHOD → web.web_client_api.loot_boxes_system.ILootBoxSystemController.getBoxInfoByCategory (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController — DECLARES_METHOD → web.web_client_api.loot_boxes_system.ILootBoxSystemController.getBoxes (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController — DECLARES_METHOD → web.web_client_api.loot_boxes_system.ILootBoxSystemController.getBoxesCount (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController — DECLARES_METHOD → web.web_client_api.loot_boxes_system.ILootBoxSystemController.getBoxesCountToGuaranteed (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController — DECLARES_METHOD → web.web_client_api.loot_boxes_system.ILootBoxSystemController.getBoxesIDs (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController — DECLARES_METHOD → web.web_client_api.loot_boxes_system.ILootBoxSystemController.getBoxesInfo (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController — DECLARES_METHOD → web.web_client_api.loot_boxes_system.ILootBoxSystemController.getBoxesPriority (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController — DECLARES_METHOD → web.web_client_api.loot_boxes_system.ILootBoxSystemController.getPendingRerollRewards (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController — DECLARES_METHOD → web.web_client_api.loot_boxes_system.ILootBoxSystemController.getSetting (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController — DECLARES_METHOD → web.web_client_api.loot_boxes_system.ILootBoxSystemController.getStatistics (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController — DECLARES_METHOD → web.web_client_api.loot_boxes_system.ILootBoxSystemController.isActive (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController — DECLARES_METHOD → web.web_client_api.loot_boxes_system.ILootBoxSystemController.isAvailable (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController — DECLARES_METHOD → web.web_client_api.loot_boxes_system.ILootBoxSystemController.isEnabled (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController — DECLARES_METHOD → web.web_client_api.loot_boxes_system.ILootBoxSystemController.isEnoughMoneyForReroll (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController — DECLARES_METHOD → web.web_client_api.loot_boxes_system.ILootBoxSystemController.resetStatistics (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController — DECLARES_METHOD → web.web_client_api.loot_boxes_system.ILootBoxSystemController.setSetting (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController — DECLARES_METHOD → web.web_client_api.loot_boxes_system.ILootBoxSystemController.useStats (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController — DECLARES_PROPERTY → web.web_client_api.loot_boxes_system.ILootBoxSystemController.eventNames (Runtime property descriptor)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController — DECLARES_PROPERTY → web.web_client_api.loot_boxes_system.ILootBoxSystemController.isLootBoxesAvailable (Runtime property descriptor)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController — DECLARES_PROPERTY → web.web_client_api.loot_boxes_system.ILootBoxSystemController.mainEntryPoint (Runtime property descriptor)
- web.web_client_api.loot_boxes_system.ILootBoxSystemController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.web_client_api.loot_boxes_system.ItemPackTypeGroup — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.web_client_api.loot_boxes_system.ItemPackType — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.web_client_api.loot_boxes_system.LootBoxSystemWebApi — DECLARES_METHOD → web.web_client_api.loot_boxes_system.LootBoxSystemWebApi._LootBoxSystemWebApi__addBonusesInfo (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.LootBoxSystemWebApi — DECLARES_METHOD → web.web_client_api.loot_boxes_system.LootBoxSystemWebApi._LootBoxSystemWebApi__isExistingBonus (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.LootBoxSystemWebApi — DECLARES_METHOD → web.web_client_api.loot_boxes_system.LootBoxSystemWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.LootBoxSystemWebApi — DECLARES_METHOD → web.web_client_api.loot_boxes_system.LootBoxSystemWebApi.getLootBoxInfo (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.LootBoxSystemWebApi — DECLARES_METHOD → web.web_client_api.loot_boxes_system.LootBoxSystemWebApi.showBox (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.LootBoxSystemWebApi — DECLARES_METHOD → web.web_client_api.loot_boxes_system.LootBoxSystemWebApi.showInfoPage (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.LootBoxSystemWebApi — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.boosterIconPath (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getBonusIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getFilterLevel (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getFilterNation (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getLevelIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getMapPath (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getNationFlag (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getResource (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getSeasonImage (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getTokenImage (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — DECLARES_METHOD → web.web_client_api.loot_boxes_system.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- web.web_client_api.loot_boxes_system.RES_ICONS — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.loot_boxes_system.ViewID — INHERITS → __builtin__.str (Runtime class __bases__)
- web.web_client_api.loot_boxes_system.ViewID — INHERITS → enum.Enum (Runtime class __bases__)
- web.web_client_api.loot_boxes_system.ViewsIDs — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.loot_boxes_system.W2CSchema — INHERITS → web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.loot_boxes_system.WebCommandException — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- web.web_client_api.loot_boxes_system._LootBoxInfo — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.loot_boxes_system._ShowInfoSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.loot_boxes_system._ShowViewSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.loot_boxes_system.basestring — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.loot_boxes_system — EXPOSES_RUNTIME_INSTANCE → gui.lootbox_system.base.common._ViewsResolver (Instance found in module global namespace)
- web.web_client_api.loot_boxes_system — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:15:31Z | runtime_introspection | Read-only REPL inventory: 175 symbols and 169 relationships.
