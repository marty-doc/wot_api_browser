# gui.Scaleform.daapi.view.lobby.techtree.techtree_dp runtime API

- Module: gui.Scaleform.daapi.view.lobby.techtree.techtree_dp
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:35:40Z
- Symbols: 118
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "BaseNode", 
    "DEFAULT_UNLOCK_PROPS", 
    "DISPLAY_SETTINGS", 
    "GUI_ITEM_TYPE", 
    "GUI_ITEM_TYPE_NAMES", 
    "GUI_NATIONS_ORDER_INDEX", 
    "IItemsCache", 
    "IS_DEVELOPMENT", 
    "ITechTreeEventsListener", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "NATION_TREE_REL_FILE_PATH", 
    "NATION_TREE_REL_PREMIUM_FILE_PATH", 
    "NODE_ORDER_PREFIX_COMMON", 
    "NODE_ORDER_PREFIX_PREMIUM", 
    "REQ_CRITERIA", 
    "ResMgr", 
    "SoftException", 
    "TOOLTIPS_CONSTANTS", 
    "TREE_SHARED_REL_FILE_PATH", 
    "UNKNOWN_VEHICLE_LEVEL", 
    "UnlockProps", 
    "UnlockStats", 
    "_AnnouncementInfo", 
    "_ConfigError", 
    "_TechTreeDataProvider", 
    "_VEHICLE", 
    "_VEHICLE_TYPE_NAME", 
    "_makeLines", 
    "_xml", 
    "absolute_import", 
    "calculateMaxPossibleFreeXp", 
    "defaultdict", 
    "dependency", 
    "g_techTreeDP", 
    "getTypeOfCompactDescr", 
    "listvalues", 
    "namedtuple", 
    "nations", 
    "operator", 
    "typing", 
    "vehicles", 
    "viewitems", 
    "viewvalues", 
    "xrange"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.BaseNode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "isAnnouncement", 
    "isFound", 
    "itemTypeID", 
    "nationID", 
    "nodeCD", 
    "nodeName", 
    "order"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.DEFAULT_UNLOCK_PROPS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "parentID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "unlockIdx", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "xpCost", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "required", 
      "type": "__builtin__.set"
    }, 
    {
      "name": "discount", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "xpFullCost", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockProps"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache", 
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

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "actions", 
    "fini", 
    "getActiveAction", 
    "getFinishTime", 
    "getNations", 
    "getTimeTillEnd", 
    "getUserName", 
    "getVehicles", 
    "hasActiveAction", 
    "init", 
    "onEventsUpdated", 
    "onSettingsChanged", 
    "setNationViewed"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener.actions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/techtree_events.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener.getActiveAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleCD", 
      "nationID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/techtree_events.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener.getFinishTime

- Kind: method
- Signature: (self, actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/techtree_events.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener.getNations

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "unviewed", 
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/techtree_events.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener.getTimeTillEnd

- Kind: method
- Signature: (self, actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/techtree_events.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener.getUserName

- Kind: method
- Signature: (self, actionID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "actionID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/techtree_events.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener.getVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/techtree_events.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener.hasActiveAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleCD", 
      "nationID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/techtree_events.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/techtree_events.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener.setNationViewed

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/techtree_events.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.NATION_TREE_REL_FILE_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.NATION_TREE_REL_PREMIUM_FILE_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.NODE_ORDER_PREFIX_COMMON

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.NODE_ORDER_PREFIX_PREMIUM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA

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

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA", 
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

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA", 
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

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA", 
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

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA", 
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

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA", 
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

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA", 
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

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA", 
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

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.SoftException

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

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.TOOLTIPS_CONSTANTS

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

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.TREE_SHARED_REL_FILE_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UNKNOWN_VEHICLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UnlockProps

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "makeTuple"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockProps"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UnlockProps.makeTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UnlockProps", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UnlockStats

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getVehTotalXP", 
    "getVehXP", 
    "isSeqUnlocked", 
    "isUnlocked"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockStats"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UnlockStats.getVehTotalXP

- Kind: method
- Signature: (self, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UnlockStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nodeCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UnlockStats.getVehXP

- Kind: method
- Signature: (self, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UnlockStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nodeCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UnlockStats.isSeqUnlocked

- Kind: method
- Signature: (self, seq)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UnlockStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seq"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UnlockStats.isUnlocked

- Kind: method
- Signature: (self, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UnlockStats", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nodeCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/settings.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_AnnouncementInfo(userString, tooltip, tags, level, icon, isElite)

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "icon", 
    "isElite", 
    "level", 
    "tags", 
    "tooltip", 
    "userString"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _AnnouncementInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _AnnouncementInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo.tooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo.userString

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._ConfigError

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

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "_TechTreeDataProvider__announcementCDToName", 
    "_TechTreeDataProvider__announcements", 
    "_TechTreeDataProvider__availableNations", 
    "_TechTreeDataProvider__displayInfo", 
    "_TechTreeDataProvider__displaySettings", 
    "_TechTreeDataProvider__getLineInfo", 
    "_TechTreeDataProvider__getNextTypeID", 
    "_TechTreeDataProvider__getNodeByName", 
    "_TechTreeDataProvider__gridSettings", 
    "_TechTreeDataProvider__isBoundActionNode", 
    "_TechTreeDataProvider__loaded", 
    "_TechTreeDataProvider__makeAbsoluteCoordinates", 
    "_TechTreeDataProvider__makeGridCoordsWithRoot", 
    "_TechTreeDataProvider__makeGridCoordsWoRoot", 
    "_TechTreeDataProvider__makeGridSettings", 
    "_TechTreeDataProvider__nextAnnouncements", 
    "_TechTreeDataProvider__nextLevels", 
    "_TechTreeDataProvider__nextTypeIDs", 
    "_TechTreeDataProvider__nodes", 
    "_TechTreeDataProvider__override", 
    "_TechTreeDataProvider__premiumGridSettings", 
    "_TechTreeDataProvider__readAnnouncements", 
    "_TechTreeDataProvider__readAvailableNations", 
    "_TechTreeDataProvider__readDefaultLine", 
    "_TechTreeDataProvider__readNation", 
    "_TechTreeDataProvider__readNodeLines", 
    "_TechTreeDataProvider__readNodeList", 
    "_TechTreeDataProvider__readShared", 
    "_TechTreeDataProvider__readSharedMetrics", 
    "_TechTreeDataProvider__topItems", 
    "_TechTreeDataProvider__topLevels", 
    "_TechTreeDataProvider__unlockPrices", 
    "_clear", 
    "_findNext2Unlock", 
    "_getNationsMenuItem", 
    "getAllPossibleItems2Unlock", 
    "getAllVehiclePossibleXP", 
    "getAnnouncementByCD", 
    "getAnnouncementByName", 
    "getAvailableNations", 
    "getAvailableNationsIndices", 
    "getBlueprintDiscountData", 
    "getDisplaySettings", 
    "getGridSettings", 
    "getNationTreeIterator", 
    "getNationsMenuDataProvider", 
    "getNext2UnlockByItems", 
    "getNextAnnouncements", 
    "getNextLevel", 
    "getOldAndNewCost", 
    "getPremiumGridSettings", 
    "getTopLevel", 
    "getUnlockPrices", 
    "getUnlockProps", 
    "getUnlockedVehicleItems", 
    "isActionEndNode", 
    "isActionStartNode", 
    "isNext2Unlock", 
    "isVehicleAvailableToUnlock", 
    "itemsCache", 
    "load", 
    "setOverride", 
    "techTreeEventsListener"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__getLineInfo

- Kind: method
- Signature: (self, xmlCtx, lineName, nodeCD, outPin, inPin, lineShared)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "lineName", 
      "nodeCD", 
      "outPin", 
      "inPin", 
      "lineShared"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/techtree_dp.py", 
    "first_line": 800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__getNextTypeID

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/techtree_dp.py", 
    "first_line": 886, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__getNodeByName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "nodeName", 
      "nationID", 
      "order"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/techtree_dp.py", 
    "first_line": 897, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__isBoundActionNode

- Kind: method
- Signature: (self, node, boundNodes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "node", 
      "boundNodes"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/techtree_dp.py", 
    "first_line": 942, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__makeAbsoluteCoordinates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/techtree_dp.py", 
    "first_line": 1205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__makeGridCoordsWithRoot

- Kind: method
- Signature: (self, grid, rows, columns)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "grid", 
      "rows", 
      "columns"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/techtree_dp.py", 
    "first_line": 1238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__makeGridCoordsWoRoot

- Kind: method
- Signature: (self, grid, rows, columns)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "grid", 
      "rows", 
      "columns"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/techtree_dp.py", 
    "first_line": 1263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__makeGridSettings

- Kind: method
- Signature: (self, grid, rows, columns)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "grid", 
      "rows", 
      "columns"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/techtree_dp.py", 
    "first_line": 1277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__readAnnouncements

- Kind: method
- Signature: (self, xmlCtx, root)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "root"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/techtree_dp.py", 
    "first_line": 863, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__readAvailableNations

- Kind: method
- Signature: (self, xmlCtx, root)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "root"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/techtree_dp.py", 
    "first_line": 832, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__readDefaultLine

- Kind: method
- Signature: (self, shared, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "shared", 
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/techtree_dp.py", 
    "first_line": 780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__readNation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "shared", 
      "nation", 
      "clearCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/techtree_dp.py", 
    "first_line": 1048, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__readNodeLines

- Kind: method
- Signature: (self, parentCD, nation, xmlCtx, section, shared)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "parentCD", 
      "nation", 
      "xmlCtx", 
      "section", 
      "shared"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/techtree_dp.py", 
    "first_line": 952, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__readNodeList

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "shared", 
      "nation", 
      "xmlPath", 
      "clearCache", 
      "orderPrefix"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/techtree_dp.py", 
    "first_line": 1076, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__readShared

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clearCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/techtree_dp.py", 
    "first_line": 604, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__readSharedMetrics

- Kind: method
- Signature: (self, shared, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "shared", 
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/techtree_dp.py", 
    "first_line": 685, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/techtree_dp.py", 
    "first_line": 509, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._findNext2Unlock

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "compare", 
      "xps", 
      "freeXP"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "", 
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/techtree_dp.py", 
    "first_line": 533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._getNationsMenuItem

- Kind: method
- Signature: (self, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nation"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/techtree_dp.py", 
    "first_line": 347, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getAllPossibleItems2Unlock

- Kind: method
- Signature: (self, vehicle, unlocked)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "unlocked"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/techtree_dp.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getAllVehiclePossibleXP

- Kind: method
- Signature: (self, nodeCD, unlockStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "nodeCD", 
      "unlockStats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/techtree_dp.py", 
    "first_line": 408, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getAnnouncementByCD

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/techtree_dp.py", 
    "first_line": 473, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getAnnouncementByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/techtree_dp.py", 
    "first_line": 461, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getAvailableNations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/techtree_dp.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getAvailableNationsIndices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/techtree_dp.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getBlueprintDiscountData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "vehicleCD", 
      "level", 
      "xpCost", 
      "blueprintCount"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/techtree_dp.py", 
    "first_line": 455, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getDisplaySettings

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/techtree_dp.py", 
    "first_line": 149, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getGridSettings

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/techtree_dp.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getNationTreeIterator

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/techtree_dp.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getNationsMenuDataProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/techtree_dp.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getNext2UnlockByItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "itemCDs", 
      "unlocked", 
      "xps", 
      "freeXP"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "0"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/techtree_dp.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getNextAnnouncements

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/techtree_dp.py", 
    "first_line": 484, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getNextLevel

- Kind: method
- Signature: (self, vTypeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vTypeCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/techtree_dp.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getOldAndNewCost

- Kind: method
- Signature: (self, vehicleCD, vehicleLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleCD", 
      "vehicleLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/techtree_dp.py", 
    "first_line": 440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getPremiumGridSettings

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "nationID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/techtree_dp.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getTopLevel

- Kind: method
- Signature: (self, vTypeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vTypeCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/techtree_dp.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getUnlockPrices

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/techtree_dp.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getUnlockProps

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleCD", 
      "vehicleLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/techtree_dp.py", 
    "first_line": 431, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getUnlockedVehicleItems

- Kind: method
- Signature: (self, vehicle, unlocked)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "unlocked"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/techtree_dp.py", 
    "first_line": 393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.isActionEndNode

- Kind: method
- Signature: (self, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "node"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/techtree_dp.py", 
    "first_line": 497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.isActionStartNode

- Kind: method
- Signature: (self, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "node"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/techtree_dp.py", 
    "first_line": 503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.isNext2Unlock

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "vTypeCD", 
      "unlocked", 
      "xps", 
      "freeXP", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "0", 
      "-1"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/techtree_dp.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.isVehicleAvailableToUnlock

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "nodeCD", 
      "vehicleLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/techtree_dp.py", 
    "first_line": 416, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.load

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isReload"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/techtree_dp.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.setOverride

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "override"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/techtree_dp.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._VEHICLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._VEHICLE_TYPE_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._makeLines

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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/techtree/techtree_dp.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.calculateMaxPossibleFreeXp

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

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.getTypeOfCompactDescr

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "compactDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 375, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.listvalues

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "d"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 719, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.namedtuple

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
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.viewitems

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

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.viewvalues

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

### gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.xrange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.BaseNode — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener.getActiveAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener.getFinishTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener.getNations (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener.getTimeTillEnd (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener.getUserName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener.getVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener.hasActiveAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener.setNationViewed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener.actions (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.ITechTreeEventsListener — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UnlockProps — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UnlockProps.makeTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UnlockProps — INHERITS → gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockProps (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UnlockStats — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UnlockStats.getVehTotalXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UnlockStats — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UnlockStats.getVehXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UnlockStats — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UnlockStats.isSeqUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UnlockStats — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UnlockStats.isUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.UnlockStats — INHERITS → gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockStats (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo.icon (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo.isElite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo.level (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo.tags (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo.tooltip (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo.userString (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._AnnouncementInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._ConfigError — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__getLineInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__getNextTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__getNodeByName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__isBoundActionNode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__makeAbsoluteCoordinates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__makeGridCoordsWithRoot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__makeGridCoordsWoRoot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__makeGridSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__readAnnouncements (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__readAvailableNations (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__readDefaultLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__readNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__readNodeLines (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__readNodeList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__readShared (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._TechTreeDataProvider__readSharedMetrics (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._findNext2Unlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider._getNationsMenuItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getAllPossibleItems2Unlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getAllVehiclePossibleXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getAnnouncementByCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getAnnouncementByName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getAvailableNations (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getAvailableNationsIndices (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getBlueprintDiscountData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getDisplaySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getGridSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getNationTreeIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getNationsMenuDataProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getNext2UnlockByItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getNextAnnouncements (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getNextLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getOldAndNewCost (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getPremiumGridSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getTopLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getUnlockPrices (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getUnlockProps (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.getUnlockedVehicleItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.isActionEndNode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.isActionStartNode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.isNext2Unlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.isVehicleAvailableToUnlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.load (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider.setOverride (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp._TechTreeDataProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp — EXPOSES_RUNTIME_INSTANCE → gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockProps (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp — IMPORTS → ResMgr (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp — IMPORTS → items._xml (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp — IMPORTS → nations (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp — IMPORTS → operator (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.techtree.techtree_dp — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:35:40Z | runtime_introspection | Read-only REPL inventory: 118 symbols and 106 relationships.
