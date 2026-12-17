# gui.prb_control.entities.base.pre_queue.vehicles_watcher runtime API

- Module: gui.prb_control.entities.base.pre_queue.vehicles_watcher
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:56Z
- Symbols: 322
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.base.pre_queue.vehicles_watcher

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BATTLE_MODE_VEHICLE_TAGS", 
    "BaseVehiclesWatcher", 
    "IItemsCache", 
    "LimitedLevelVehiclesWatcher", 
    "MAX_VEHICLE_LEVEL", 
    "MIN_VEHICLE_LEVEL", 
    "REQ_CRITERIA", 
    "RestrictedVehiclesWatcher", 
    "Vehicle", 
    "_logger", 
    "chain", 
    "dependency", 
    "g_clientUpdateManager", 
    "g_prbCtrlEvents", 
    "logging", 
    "typing"
  ]
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_BATTLE_MODE_VEHICLE_TAGS", 
    "_BaseVehiclesWatcher__compareVehStateByPriority", 
    "_BaseVehiclesWatcher__itemsCache", 
    "_BaseVehiclesWatcher__setCustomStates", 
    "_VEH_STATE_PRIORITIES", 
    "_clearCustomsStates", 
    "_getUnsuitableVehicles", 
    "_getUnsuitableVehiclesBase", 
    "_getVehiclesCustomStates", 
    "_update", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher._BaseVehiclesWatcher__compareVehStateByPriority

- Kind: method
- Signature: (self, oldState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "oldState", 
      "newState"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/vehicles_watcher.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher._BaseVehiclesWatcher__setCustomStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/vehicles_watcher.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher._clearCustomsStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/vehicles_watcher.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher._getUnsuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onClear"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/vehicles_watcher.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher._getUnsuitableVehiclesBase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/vehicles_watcher.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher._getVehiclesCustomStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onClear"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/vehicles_watcher.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher._update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/vehicles_watcher.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/vehicles_watcher.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/vehicles_watcher.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.IItemsCache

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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.IItemsCache"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.IItemsCache", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.IItemsCache", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.IItemsCache"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.IItemsCache", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.IItemsCache", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.IItemsCache"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_LimitedLevelVehiclesWatcher__itemsCache", 
    "_getUnsuitableVehicles", 
    "_getValidLevels", 
    "stop"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
  ]
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher._getUnsuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onClear"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/vehicles_watcher.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher._getValidLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/vehicles_watcher.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/vehicles_watcher.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.MAX_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.MIN_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.REQ_CRITERIA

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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.REQ_CRITERIA", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.REQ_CRITERIA", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.REQ_CRITERIA", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.REQ_CRITERIA", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.REQ_CRITERIA", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.REQ_CRITERIA", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.REQ_CRITERIA", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_RestrictedVehiclesWatcher__itemsCache", 
    "_getAllowedVehicleTypes", 
    "_getForbiddenVehicleClasses", 
    "_getForbiddenVehicleTypes", 
    "_getUnsuitableVehicles", 
    "stop"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
  ]
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getAllowedVehicleTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/vehicles_watcher.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getForbiddenVehicleClasses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/vehicles_watcher.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getForbiddenVehicleTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/vehicles_watcher.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getUnsuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "onClear"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/vehicles_watcher.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/pre_queue/vehicles_watcher.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle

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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle._Vehicle__calcMinMaxRentDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle._Vehicle__calcSellPrice

- Kind: method
- Signature: (self, proxy, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle._Vehicle__createModules

- Kind: method
- Signature: (self, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle._Vehicle__getCrewSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle._Vehicle__getCustomOutfitComponent

- Kind: method
- Signature: (self, proxy, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle._Vehicle__getEmptyOutfitComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle._Vehicle__getOutfit

- Kind: method
- Signature: (self, component, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle._Vehicle__getRentableState

- Kind: method
- Signature: (self, state, isCurrentPlayer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle._Vehicle__getStateLevel

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle._Vehicle__hasModulesToSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle._Vehicle__initAnchors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle._Vehicle__prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle._buildCrew

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle._calcDefaultSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle._calcSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle._mayPurchase

- Kind: method
- Signature: (self, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle._parseCompDescr

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle._parserOptDevs

- Kind: method
- Signature: (cls, layoutList, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.activeInNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.ammoMaxSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.ammoMinSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.battleAbilities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.battleBoosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.calcCrewBonuses

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.canNotBeSold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.canSell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.canTradeIn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.canTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.checkUndamagedState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.clanLock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.clearCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.clearPostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.compactDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.consumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.copyCrew

- Kind: method
- Signature: (self, otherVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.createAppliedOutfits

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.crew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.crewIndices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.currentSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.discountPercentage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.engine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.fuelTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getAllNationGroupVehs

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getAnchorBySlotId

- Kind: method
- Signature: (self, slotType, areaId, regionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getAnchors

- Kind: method
- Signature: (self, slotType, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getAnyOutfitSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getAutoUnlockedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getAutoUnlockedItemsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getBuiltInEquipmentIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getC11nItemNoveltyCounter

- Kind: method
- Signature: (self, proxy, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getC11nItemsNoveltyCounter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getCrewBySkillLevels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getCrewWithSkills

- Kind: method
- Signature: (self, skillNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getCrewWithoutAllSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getCrewWithoutSelectedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getCrystalsEarnedInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getDisclaimerTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getDisclaimerUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getEliteStatusProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getExtraIconInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getNewC11nItems

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getOutfitComponent

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getPerfectCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getPersonalDiscountPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getRentPackage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getRentPackageActionPrc

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getRentPackagesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getSimilarCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getTankmanBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getTankmanIDBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getUnlockDescrByIntCD

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getUnlocksDescr

- Kind: method
- Signature: (self, unlockIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getUnlocksDescrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getVehicleMechanicItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.groupIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.hasBattleTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.hasBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.hasConsumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.hasCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.hasDisclaimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.hasLimitedRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.hasLockMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.hasModulesToSelect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.hasNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.hasOptionalDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.hasOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.hasOutfitWithItems

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.hasRentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.hasRestoreCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.hasShells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.hasStyle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.hasTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.health

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.iconContour

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.iconSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.iconUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.iconUniqueLight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.ignoreRoleIncompatibility

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.initCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.installPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.installPostProgressionItem

- Kind: method
- Signature: (self, postProgressionItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isAmmoCanSwitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isAmmoEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isAmmoFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isAmmoFullInSetups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isAmmoNotFullInSetups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isAutoBattleBoosterEquip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isAutoEquip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isAutoEquipFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isAutoLoad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isAutoLoadFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isAutoRentStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isAutoRepair

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isAutoReturn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isAwaitingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isBroken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isCollectible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isCrewFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isCrewFullyTrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isCrewHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isCrewLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isCustomStateSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isDisabledForBuy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isDisabledInPremIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isDisabledInRoaming

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isEarnCrystals

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isEpicActionVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isEquipmentLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isExcludedFromSandbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isExternalRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isFavorite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isForbiddenToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isFreeExchange

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isFreeXpReserve

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isFullyElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isGroupReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isInPrebattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isInUnit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isInfiniteRotationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isModeHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isNationChangeAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isObserver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isOnlyForBattleRoyaleBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isOnlyForClanWarsBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isOnlyForComp7Battles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isOnlyForEpicBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isOnlyForEventBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isOnlyForMapsTrainingBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isOptionalDevicesLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isOutfitLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isPostProgressionActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isPostProgressionExists

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isPremiumIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isPreviewAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isProgressionDecalsOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isPurchased

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isReadyToFight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isReadyToPrebattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isReadyToTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isRecentlyRestored

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isRentAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isRentPromotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isRestoreAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isRestorePossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isRoleSlotActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isRoleSlotExists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isRotationApplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isRotationGroupLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isSecret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isSelected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isSetupSwitchActive

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isStorageHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isTelecom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isTelecomDealOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isTelecomRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isTradeInAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isTradeOffAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isUnrecoverable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isUnsuitableToQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isWotPlus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isXPToTman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.lastCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.lock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.maxRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.mayRent

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.mayRestore

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.mayRestoreWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.minRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.minRentPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.miscAttrs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.modelState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.modules

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.optDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.outfits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.postProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.postProgressionAvailability

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.radio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.removeOutfitForSeason

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.rentCompensation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.rentExpiryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.rentExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.rentLeftBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.rentLeftTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.rentLeftWins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.rentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.rentalIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.rentalIsOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.repairCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.restorePrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.roleActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.roleActionsLabels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.roleLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.rotationBattlesLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.rotationGroupIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.rotationGroupNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.searchableShortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.searchableUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.setCustomOutfit

- Kind: method
- Signature: (self, season, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.setCustomState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.setOutfits

- Kind: method
- Signature: (self, fromVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle", 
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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.setupLayouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.shells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.shortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.tradeInBuyPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.tradeOffPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.tradeOffPriceFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.typeBigIconResource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.typeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.typeOfLockingArena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.typeUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.unlockedBy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle"
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher._logger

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

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.chain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.base.pre_queue.vehicles_watcher.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher._BaseVehiclesWatcher__compareVehStateByPriority (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher._BaseVehiclesWatcher__setCustomStates (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher._clearCustomsStates (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher._getUnsuitableVehiclesBase (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher._getVehiclesCustomStates (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher._update (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher.start (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher.stop (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.IItemsCache — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.IItemsCache.fini (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.IItemsCache — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.IItemsCache.init (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.IItemsCache — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.IItemsCache — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.IItemsCache.update (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.IItemsCache — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.IItemsCache — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.IItemsCache.items (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.IItemsCache — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.IItemsCache.waitForSync (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher._getValidLevels (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher.stop (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.LimitedLevelVehiclesWatcher — INHERITS → gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getAllowedVehicleTypes (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getForbiddenVehicleClasses (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getForbiddenVehicleTypes (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher.stop (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.RestrictedVehiclesWatcher — INHERITS → gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle._buildCrew (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle._compare (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle._getDescriptor (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle._getShortInfo (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle._mayPurchase (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle._sortByType (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.clearCustomState (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.copyCrew (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getAnchors (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getCustomState (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getMechanics (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getOutfit (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getRentPackage (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getShopIcon (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getState (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.hasLockMode (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.hasOutfit (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.hasStyle (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.initCrew (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.installPostProgression (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isGroupReady (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.mayPurchase (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.mayRent (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.mayRestore (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.setCustomState (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_METHOD → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.setOutfits (Runtime class dictionary)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.battleAbilities (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.battleBoosters (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.bonuses (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.buyPrices (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.canSell (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.canTradeIn (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.canTradeOff (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.chassis (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.clanLock (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.compactDescr (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.consumables (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.crew (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.crewIndices (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.discountPercentage (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.engine (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.fuelTank (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.fullDescription (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.groupIDs (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.gun (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.hasConsumables (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.hasCrew (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.hasShells (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.hasTurrets (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.health (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.icon (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.iconContour (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.iconSmall (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.iconUnique (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.invID (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isAlive (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isBroken (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isCollectible (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isCrewFull (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isDisabled (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isElite (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isEvent (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isExternalRent (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isFavorite (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isFullyElite (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isInBattle (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isInUnit (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isLocked (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isModeHidden (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isObserver (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isPremium (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isPurchased (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isRentable (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isRented (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isScout (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isSecret (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isSelected (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isSpecial (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isTelecom (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isUnique (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isWotPlus (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.isXPToTman (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.lastCrew (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.level (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.lock (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.longUserName (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.minRentDuration (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.minRentPrice (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.miscAttrs (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.modelState (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.modules (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.name (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.optDevices (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.outfits (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.postProgression (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.radio (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.rentCompensation (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.rentPackages (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.repairCost (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.restorePrice (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.role (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.roleActions (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.roleLabel (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.searchableUserName (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.settings (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.setupLayouts (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.shells (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.shortUserName (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.tags (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.turret (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.type (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.typeDescr (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.typeUserName (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.unlockedBy (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.userName (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — DECLARES_PROPERTY → gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle.xp (Runtime property descriptor)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.Vehicle — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher.chain — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher — IMPORTS → logging (Runtime module namespace reference)
- gui.prb_control.entities.base.pre_queue.vehicles_watcher — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:56Z | runtime_introspection | Read-only REPL inventory: 322 symbols and 322 relationships.
