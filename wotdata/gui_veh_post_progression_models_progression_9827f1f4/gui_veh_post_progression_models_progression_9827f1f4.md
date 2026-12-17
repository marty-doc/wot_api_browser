# gui.veh_post_progression.models.progression runtime API

- Module: gui.veh_post_progression.models.progression
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:48:39Z
- Symbols: 116
- Resources: 0

## Runtime symbols

### gui.veh_post_progression.models.progression

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "AvailabilityCheckResult", 
    "Enum", 
    "ExtendedMoney", 
    "FEATURE_BY_GROUP_ID", 
    "GUI_ITEM_TYPE", 
    "GUI_ITEM_TYPE_NAMES", 
    "IItemsCache", 
    "IVehiclePostProgressionController", 
    "LOCK_REASON", 
    "OrderedStepsIterator", 
    "PostProgressionAvailability", 
    "PostProgressionCompletion", 
    "PostProgressionItem", 
    "PostProgressionStepItem", 
    "ROLESLOT_FEATURE", 
    "UnorederdStepsIterator", 
    "VEH_SKILL_TREE_ID_OFFSET", 
    "VehicleState", 
    "_LOCK_TO_STATE", 
    "dependency", 
    "namedtuple", 
    "typing", 
    "unique", 
    "vehicles"
  ]
}

### gui.veh_post_progression.models.progression.AvailabilityCheckResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.veh_post_progression.models.progression.AvailabilityCheckResult"
  ]
}

### gui.veh_post_progression.models.progression.Enum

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

### gui.veh_post_progression.models.progression.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.Enum", 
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

### gui.veh_post_progression.models.progression.ExtendedMoney

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "UNDEFINED", 
    "WEIGHT", 
    "freeXP", 
    "isXPCompound", 
    "toMoneyTuple", 
    "vehXP", 
    "xp"
  ], 
  "bases": [
    "gui.shared.money.Money"
  ]
}

### gui.veh_post_progression.models.progression.ExtendedMoney.freeXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.progression.ExtendedMoney"
}

### gui.veh_post_progression.models.progression.ExtendedMoney.isXPCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.ExtendedMoney", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/ext_money.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.ExtendedMoney.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.ExtendedMoney", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/ext_money.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.ExtendedMoney.vehXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.progression.ExtendedMoney"
}

### gui.veh_post_progression.models.progression.ExtendedMoney.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.progression.ExtendedMoney"
}

### gui.veh_post_progression.models.progression.GUI_ITEM_TYPE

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

### gui.veh_post_progression.models.progression.IItemsCache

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

### gui.veh_post_progression.models.progression.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.progression.IItemsCache"
}

### gui.veh_post_progression.models.progression.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.IItemsCache", 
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

### gui.veh_post_progression.models.progression.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.IItemsCache", 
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

### gui.veh_post_progression.models.progression.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.progression.IItemsCache"
}

### gui.veh_post_progression.models.progression.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.IItemsCache", 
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

### gui.veh_post_progression.models.progression.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.IItemsCache", 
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

### gui.veh_post_progression.models.progression.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.progression.IItemsCache"
}

### gui.veh_post_progression.models.progression.IVehiclePostProgressionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getInvalidProgressions", 
    "getSettings", 
    "isDisabledFor", 
    "isEnabled", 
    "isExistsFor", 
    "isSwitchSetupFeatureEnabled", 
    "processVehExtData"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.veh_post_progression.models.progression.IVehiclePostProgressionController.getInvalidProgressions

- Kind: method
- Signature: (self, diff, existingIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.IVehiclePostProgressionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "diff", 
      "existingIDs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.IVehiclePostProgressionController.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.IVehiclePostProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.IVehiclePostProgressionController.isDisabledFor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.IVehiclePostProgressionController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "settings", 
      "skipRentalIsOver"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3078, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.IVehiclePostProgressionController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.IVehiclePostProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3085, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.IVehiclePostProgressionController.isExistsFor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.IVehiclePostProgressionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehType", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.IVehiclePostProgressionController.isSwitchSetupFeatureEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.IVehiclePostProgressionController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3099, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.IVehiclePostProgressionController.processVehExtData

- Kind: method
- Signature: (self, vehType, extData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.IVehiclePostProgressionController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehType", 
      "extData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.LOCK_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ANY_MASK", 
    "BREAKER", 
    "IN_QUEUE", 
    "NONE", 
    "ON_ARENA", 
    "PREBATTLE", 
    "UNIT"
  ], 
  "bases": []
}

### gui.veh_post_progression.models.progression.OrderedStepsIterator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_OrderedStepsIterator__fifo", 
    "_OrderedStepsIterator__visited", 
    "_getOrderedUnlocks", 
    "next"
  ], 
  "bases": [
    "gui.veh_post_progression.models.iterators.UnorederdStepsIterator"
  ]
}

### gui.veh_post_progression.models.progression.OrderedStepsIterator._getOrderedUnlocks

- Kind: method
- Signature: (self, unlocks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.OrderedStepsIterator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlocks"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/iterators.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.OrderedStepsIterator.next

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.OrderedStepsIterator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/iterators.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.PostProgressionAvailability

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "AVAILABLE", 
    "NOT_EXISTS", 
    "VEH_IN_BATTLE", 
    "VEH_IN_BREAKER", 
    "VEH_IN_FORMATION", 
    "VEH_IN_QUEUE", 
    "VEH_IS_BROKEN", 
    "VEH_IS_RENTED", 
    "VEH_IS_RENT_OVER", 
    "VEH_NOT_ELITE", 
    "VEH_NOT_IN_INVENTORY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.veh_post_progression.models.progression.PostProgressionCompletion

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "EMPTY", 
    "FULL", 
    "PARTIAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.veh_post_progression.models.progression.PostProgressionItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "_PostProgressionItem__buildPostProgressionStep", 
    "_PostProgressionItem__itemsCache", 
    "_PostProgressionItem__postProgressionCtrl", 
    "_PostProgressionItem__state", 
    "_PostProgressionItem__stepsCache", 
    "_PostProgressionItem__tree", 
    "_PostProgressionItem__vehType", 
    "clone", 
    "getActiveModifications", 
    "getCompletion", 
    "getFirstPurchasableStep", 
    "getInstalledMultiIds", 
    "getRawTree", 
    "getState", 
    "getStep", 
    "getVehType", 
    "isActive", 
    "isAvailable", 
    "isDefined", 
    "isDisabled", 
    "isExists", 
    "isFeatureEnabled", 
    "isPrebattleSwitchDisabled", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isSetupSwitchActive", 
    "isVehSkillTree", 
    "itemTypeID", 
    "itemTypeName", 
    "iterOrderedSteps", 
    "iterUnorderedSteps", 
    "setState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.veh_post_progression.models.progression.PostProgressionItem._PostProgressionItem__buildPostProgressionStep

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.PostProgressionItem.clone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.PostProgressionItem.getActiveModifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "ignoreDisabled"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.PostProgressionItem.getCompletion

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.PostProgressionItem.getFirstPurchasableStep

- Kind: method
- Signature: (self, balance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "balance"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.PostProgressionItem.getInstalledMultiIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.PostProgressionItem.getRawTree

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.PostProgressionItem.getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "implicitCopy"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.PostProgressionItem.getStep

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.PostProgressionItem.getVehType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.PostProgressionItem.isActive

- Kind: method
- Signature: (self, veh)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "veh"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.PostProgressionItem.isAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "veh", 
      "unlockOnly"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.PostProgressionItem.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.PostProgressionItem.isDisabled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "veh", 
      "settings", 
      "skipRentalIsOver"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.PostProgressionItem.isExists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.PostProgressionItem.isFeatureEnabled

- Kind: method
- Signature: (self, featureName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "featureName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.PostProgressionItem.isPrebattleSwitchDisabled

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.PostProgressionItem.isRoleSlotActive

- Kind: method
- Signature: (self, veh)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "veh"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.PostProgressionItem.isRoleSlotExists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "externalState"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.PostProgressionItem.isSetupSwitchActive

- Kind: method
- Signature: (self, veh, gID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "veh", 
      "gID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.PostProgressionItem.isVehSkillTree

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.PostProgressionItem.itemTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem"
}

### gui.veh_post_progression.models.progression.PostProgressionItem.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem"
}

### gui.veh_post_progression.models.progression.PostProgressionItem.iterOrderedSteps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.PostProgressionItem.iterUnorderedSteps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.PostProgressionItem.setState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.PostProgressionStepItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_PostProgressionStepItem__action", 
    "_PostProgressionStepItem__descriptor", 
    "_PostProgressionStepItem__getState", 
    "_PostProgressionStepItem__getStateCheckResult", 
    "_PostProgressionStepItem__isRestricted", 
    "_PostProgressionStepItem__price", 
    "_PostProgressionStepItem__state", 
    "action", 
    "getDirections", 
    "getLevel", 
    "getNextStepIDs", 
    "getParentStepID", 
    "getParentStepIDs", 
    "getPosition", 
    "getPrice", 
    "getRestrictions", 
    "getState", 
    "getType", 
    "getUnlockStrategy", 
    "isLocked", 
    "isReceived", 
    "isRestricted", 
    "isUnlocked", 
    "mayPurchase", 
    "mayPurchaseWithExchange", 
    "stepID"
  ], 
  "bases": [
    "gui.veh_post_progression.models.purchase.PurchaseProvider"
  ]
}

### gui.veh_post_progression.models.progression.PostProgressionStepItem._PostProgressionStepItem__getState

- Kind: method
- Signature: (self, progressionState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionStepItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progressionState"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression_step.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.PostProgressionStepItem._PostProgressionStepItem__getStateCheckResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionStepItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression_step.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.PostProgressionStepItem.action

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionStepItem"
}

### gui.veh_post_progression.models.progression.PostProgressionStepItem.getDirections

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionStepItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression_step.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.PostProgressionStepItem.getLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionStepItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression_step.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.PostProgressionStepItem.getNextStepIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionStepItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression_step.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.PostProgressionStepItem.getParentStepID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionStepItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression_step.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.PostProgressionStepItem.getParentStepIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionStepItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression_step.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.PostProgressionStepItem.getPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionStepItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression_step.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.PostProgressionStepItem.getPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionStepItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression_step.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.PostProgressionStepItem.getRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionStepItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression_step.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.PostProgressionStepItem.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionStepItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression_step.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.PostProgressionStepItem.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionStepItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression_step.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.PostProgressionStepItem.getUnlockStrategy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionStepItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression_step.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.PostProgressionStepItem.isLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionStepItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression_step.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.PostProgressionStepItem.isReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionStepItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression_step.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.PostProgressionStepItem.isRestricted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionStepItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression_step.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.PostProgressionStepItem.isUnlocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionStepItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression_step.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.PostProgressionStepItem.mayPurchase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionStepItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "balance", 
      "ignoreState"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression_step.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.PostProgressionStepItem.mayPurchaseWithExchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionStepItem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "balance", 
      "creditsRate", 
      "ignoreState"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression_step.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.PostProgressionStepItem.stepID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.progression.PostProgressionStepItem"
}

### gui.veh_post_progression.models.progression.ROLESLOT_FEATURE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.veh_post_progression.models.progression.UnorederdStepsIterator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_postProgression", 
    "_tree"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.veh_post_progression.models.progression.VEH_SKILL_TREE_ID_OFFSET

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.veh_post_progression.models.progression.VehicleState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "_VehicleState__getDefaultDisabledSwitchesState", 
    "_VehicleState__getDefaultFeaturesState", 
    "_VehicleState__getDefaultPairsState", 
    "_VehicleState__getDefaultUnlocksState", 
    "_disabledSwitches", 
    "_features", 
    "_pairs", 
    "_unlocks", 
    "addDisabledSwitch", 
    "addFeature", 
    "addUnlock", 
    "clean", 
    "disabledSwitches", 
    "features", 
    "getDefaultState", 
    "getPair", 
    "hasFeature", 
    "isEmpty", 
    "isResearchedTree", 
    "isSwitchDisabled", 
    "isUnlocked", 
    "pairs", 
    "removeDisabledSwitch", 
    "removeFeature", 
    "removePair", 
    "removeUnlock", 
    "setPair", 
    "toActionCDs", 
    "toBattleActionCDsPack", 
    "toRawData", 
    "toggleSwitchLayout", 
    "unlocks"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.veh_post_progression.models.progression.VehicleState._VehicleState__getDefaultDisabledSwitchesState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 456, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.VehicleState._VehicleState__getDefaultFeaturesState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.VehicleState._VehicleState__getDefaultPairsState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.VehicleState._VehicleState__getDefaultUnlocksState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.VehicleState.addDisabledSwitch

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.VehicleState.addFeature

- Kind: method
- Signature: (self, featureID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "featureID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.VehicleState.addUnlock

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.VehicleState.clean

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "removeUnlocks", 
      "removePairs", 
      "removeFeatures", 
      "removeDisabledSwitches"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True", 
      "True", 
      "True"
    ], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.VehicleState.disabledSwitches

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState"
}

### gui.veh_post_progression.models.progression.VehicleState.features

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState"
}

### gui.veh_post_progression.models.progression.VehicleState.getDefaultState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.VehicleState.getPair

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.VehicleState.hasFeature

- Kind: method
- Signature: (self, featureID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "featureID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.VehicleState.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.VehicleState.isResearchedTree

- Kind: method
- Signature: (self, tree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tree"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.VehicleState.isSwitchDisabled

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.VehicleState.isUnlocked

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.VehicleState.pairs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState"
}

### gui.veh_post_progression.models.progression.VehicleState.removeDisabledSwitch

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.VehicleState.removeFeature

- Kind: method
- Signature: (self, featureID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "featureID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.VehicleState.removePair

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.VehicleState.removeUnlock

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.VehicleState.setPair

- Kind: method
- Signature: (self, stepID, pairTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stepID", 
      "pairTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.VehicleState.toActionCDs

- Kind: method
- Signature: (self, tree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tree"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 404, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.VehicleState.toBattleActionCDsPack

- Kind: method
- Signature: (self, tree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tree"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.VehicleState.toRawData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.VehicleState.toggleSwitchLayout

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.models.progression.VehicleState.unlocks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_post_progression.models.progression.VehicleState"
}

### gui.veh_post_progression.models.progression.namedtuple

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

### gui.veh_post_progression.models.progression.unique

- Kind: function
- Signature: (enumeration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "enumeration"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/enum34-1.1.10/enum/__init__.py", 
    "first_line": 825, 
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

- gui.veh_post_progression.models.progression.AvailabilityCheckResult — INHERITS → gui.veh_post_progression.models.progression.AvailabilityCheckResult (Runtime class __bases__)
- gui.veh_post_progression.models.progression.Enum — DECLARES_METHOD → gui.veh_post_progression.models.progression.Enum._convert (Runtime class dictionary)
- gui.veh_post_progression.models.progression.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.veh_post_progression.models.progression.ExtendedMoney — DECLARES_METHOD → gui.veh_post_progression.models.progression.ExtendedMoney.isXPCompound (Runtime class dictionary)
- gui.veh_post_progression.models.progression.ExtendedMoney — DECLARES_METHOD → gui.veh_post_progression.models.progression.ExtendedMoney.toMoneyTuple (Runtime class dictionary)
- gui.veh_post_progression.models.progression.ExtendedMoney — DECLARES_PROPERTY → gui.veh_post_progression.models.progression.ExtendedMoney.freeXP (Runtime property descriptor)
- gui.veh_post_progression.models.progression.ExtendedMoney — DECLARES_PROPERTY → gui.veh_post_progression.models.progression.ExtendedMoney.vehXP (Runtime property descriptor)
- gui.veh_post_progression.models.progression.ExtendedMoney — DECLARES_PROPERTY → gui.veh_post_progression.models.progression.ExtendedMoney.xp (Runtime property descriptor)
- gui.veh_post_progression.models.progression.ExtendedMoney — INHERITS → gui.shared.money.Money (Runtime class __bases__)
- gui.veh_post_progression.models.progression.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.veh_post_progression.models.progression.IItemsCache — DECLARES_METHOD → gui.veh_post_progression.models.progression.IItemsCache.fini (Runtime class dictionary)
- gui.veh_post_progression.models.progression.IItemsCache — DECLARES_METHOD → gui.veh_post_progression.models.progression.IItemsCache.init (Runtime class dictionary)
- gui.veh_post_progression.models.progression.IItemsCache — DECLARES_METHOD → gui.veh_post_progression.models.progression.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.veh_post_progression.models.progression.IItemsCache — DECLARES_METHOD → gui.veh_post_progression.models.progression.IItemsCache.update (Runtime class dictionary)
- gui.veh_post_progression.models.progression.IItemsCache — DECLARES_PROPERTY → gui.veh_post_progression.models.progression.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.veh_post_progression.models.progression.IItemsCache — DECLARES_PROPERTY → gui.veh_post_progression.models.progression.IItemsCache.items (Runtime property descriptor)
- gui.veh_post_progression.models.progression.IItemsCache — DECLARES_PROPERTY → gui.veh_post_progression.models.progression.IItemsCache.waitForSync (Runtime property descriptor)
- gui.veh_post_progression.models.progression.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.veh_post_progression.models.progression.IVehiclePostProgressionController — DECLARES_METHOD → gui.veh_post_progression.models.progression.IVehiclePostProgressionController.getInvalidProgressions (Runtime class dictionary)
- gui.veh_post_progression.models.progression.IVehiclePostProgressionController — DECLARES_METHOD → gui.veh_post_progression.models.progression.IVehiclePostProgressionController.getSettings (Runtime class dictionary)
- gui.veh_post_progression.models.progression.IVehiclePostProgressionController — DECLARES_METHOD → gui.veh_post_progression.models.progression.IVehiclePostProgressionController.isDisabledFor (Runtime class dictionary)
- gui.veh_post_progression.models.progression.IVehiclePostProgressionController — DECLARES_METHOD → gui.veh_post_progression.models.progression.IVehiclePostProgressionController.isEnabled (Runtime class dictionary)
- gui.veh_post_progression.models.progression.IVehiclePostProgressionController — DECLARES_METHOD → gui.veh_post_progression.models.progression.IVehiclePostProgressionController.isExistsFor (Runtime class dictionary)
- gui.veh_post_progression.models.progression.IVehiclePostProgressionController — DECLARES_METHOD → gui.veh_post_progression.models.progression.IVehiclePostProgressionController.isSwitchSetupFeatureEnabled (Runtime class dictionary)
- gui.veh_post_progression.models.progression.IVehiclePostProgressionController — DECLARES_METHOD → gui.veh_post_progression.models.progression.IVehiclePostProgressionController.processVehExtData (Runtime class dictionary)
- gui.veh_post_progression.models.progression.IVehiclePostProgressionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.veh_post_progression.models.progression.OrderedStepsIterator — DECLARES_METHOD → gui.veh_post_progression.models.progression.OrderedStepsIterator._getOrderedUnlocks (Runtime class dictionary)
- gui.veh_post_progression.models.progression.OrderedStepsIterator — DECLARES_METHOD → gui.veh_post_progression.models.progression.OrderedStepsIterator.next (Runtime class dictionary)
- gui.veh_post_progression.models.progression.OrderedStepsIterator — INHERITS → gui.veh_post_progression.models.iterators.UnorederdStepsIterator (Runtime class __bases__)
- gui.veh_post_progression.models.progression.PostProgressionAvailability — INHERITS → enum.Enum (Runtime class __bases__)
- gui.veh_post_progression.models.progression.PostProgressionCompletion — INHERITS → enum.Enum (Runtime class __bases__)
- gui.veh_post_progression.models.progression.PostProgressionItem — DECLARES_METHOD → gui.veh_post_progression.models.progression.PostProgressionItem._PostProgressionItem__buildPostProgressionStep (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionItem — DECLARES_METHOD → gui.veh_post_progression.models.progression.PostProgressionItem.clone (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionItem — DECLARES_METHOD → gui.veh_post_progression.models.progression.PostProgressionItem.getActiveModifications (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionItem — DECLARES_METHOD → gui.veh_post_progression.models.progression.PostProgressionItem.getCompletion (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionItem — DECLARES_METHOD → gui.veh_post_progression.models.progression.PostProgressionItem.getFirstPurchasableStep (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionItem — DECLARES_METHOD → gui.veh_post_progression.models.progression.PostProgressionItem.getInstalledMultiIds (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionItem — DECLARES_METHOD → gui.veh_post_progression.models.progression.PostProgressionItem.getRawTree (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionItem — DECLARES_METHOD → gui.veh_post_progression.models.progression.PostProgressionItem.getState (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionItem — DECLARES_METHOD → gui.veh_post_progression.models.progression.PostProgressionItem.getStep (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionItem — DECLARES_METHOD → gui.veh_post_progression.models.progression.PostProgressionItem.getVehType (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionItem — DECLARES_METHOD → gui.veh_post_progression.models.progression.PostProgressionItem.isActive (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionItem — DECLARES_METHOD → gui.veh_post_progression.models.progression.PostProgressionItem.isAvailable (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionItem — DECLARES_METHOD → gui.veh_post_progression.models.progression.PostProgressionItem.isDefined (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionItem — DECLARES_METHOD → gui.veh_post_progression.models.progression.PostProgressionItem.isDisabled (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionItem — DECLARES_METHOD → gui.veh_post_progression.models.progression.PostProgressionItem.isExists (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionItem — DECLARES_METHOD → gui.veh_post_progression.models.progression.PostProgressionItem.isFeatureEnabled (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionItem — DECLARES_METHOD → gui.veh_post_progression.models.progression.PostProgressionItem.isPrebattleSwitchDisabled (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionItem — DECLARES_METHOD → gui.veh_post_progression.models.progression.PostProgressionItem.isRoleSlotActive (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionItem — DECLARES_METHOD → gui.veh_post_progression.models.progression.PostProgressionItem.isRoleSlotExists (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionItem — DECLARES_METHOD → gui.veh_post_progression.models.progression.PostProgressionItem.isSetupSwitchActive (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionItem — DECLARES_METHOD → gui.veh_post_progression.models.progression.PostProgressionItem.isVehSkillTree (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionItem — DECLARES_METHOD → gui.veh_post_progression.models.progression.PostProgressionItem.iterOrderedSteps (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionItem — DECLARES_METHOD → gui.veh_post_progression.models.progression.PostProgressionItem.iterUnorderedSteps (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionItem — DECLARES_METHOD → gui.veh_post_progression.models.progression.PostProgressionItem.setState (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionItem — DECLARES_PROPERTY → gui.veh_post_progression.models.progression.PostProgressionItem.itemTypeID (Runtime property descriptor)
- gui.veh_post_progression.models.progression.PostProgressionItem — DECLARES_PROPERTY → gui.veh_post_progression.models.progression.PostProgressionItem.itemTypeName (Runtime property descriptor)
- gui.veh_post_progression.models.progression.PostProgressionItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.veh_post_progression.models.progression.PostProgressionStepItem — DECLARES_METHOD → gui.veh_post_progression.models.progression.PostProgressionStepItem._PostProgressionStepItem__getState (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionStepItem — DECLARES_METHOD → gui.veh_post_progression.models.progression.PostProgressionStepItem._PostProgressionStepItem__getStateCheckResult (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionStepItem — DECLARES_METHOD → gui.veh_post_progression.models.progression.PostProgressionStepItem.getDirections (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionStepItem — DECLARES_METHOD → gui.veh_post_progression.models.progression.PostProgressionStepItem.getLevel (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionStepItem — DECLARES_METHOD → gui.veh_post_progression.models.progression.PostProgressionStepItem.getNextStepIDs (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionStepItem — DECLARES_METHOD → gui.veh_post_progression.models.progression.PostProgressionStepItem.getParentStepID (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionStepItem — DECLARES_METHOD → gui.veh_post_progression.models.progression.PostProgressionStepItem.getParentStepIDs (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionStepItem — DECLARES_METHOD → gui.veh_post_progression.models.progression.PostProgressionStepItem.getPosition (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionStepItem — DECLARES_METHOD → gui.veh_post_progression.models.progression.PostProgressionStepItem.getPrice (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionStepItem — DECLARES_METHOD → gui.veh_post_progression.models.progression.PostProgressionStepItem.getRestrictions (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionStepItem — DECLARES_METHOD → gui.veh_post_progression.models.progression.PostProgressionStepItem.getState (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionStepItem — DECLARES_METHOD → gui.veh_post_progression.models.progression.PostProgressionStepItem.getType (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionStepItem — DECLARES_METHOD → gui.veh_post_progression.models.progression.PostProgressionStepItem.getUnlockStrategy (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionStepItem — DECLARES_METHOD → gui.veh_post_progression.models.progression.PostProgressionStepItem.isLocked (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionStepItem — DECLARES_METHOD → gui.veh_post_progression.models.progression.PostProgressionStepItem.isReceived (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionStepItem — DECLARES_METHOD → gui.veh_post_progression.models.progression.PostProgressionStepItem.isRestricted (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionStepItem — DECLARES_METHOD → gui.veh_post_progression.models.progression.PostProgressionStepItem.isUnlocked (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionStepItem — DECLARES_METHOD → gui.veh_post_progression.models.progression.PostProgressionStepItem.mayPurchase (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionStepItem — DECLARES_METHOD → gui.veh_post_progression.models.progression.PostProgressionStepItem.mayPurchaseWithExchange (Runtime class dictionary)
- gui.veh_post_progression.models.progression.PostProgressionStepItem — DECLARES_PROPERTY → gui.veh_post_progression.models.progression.PostProgressionStepItem.action (Runtime property descriptor)
- gui.veh_post_progression.models.progression.PostProgressionStepItem — DECLARES_PROPERTY → gui.veh_post_progression.models.progression.PostProgressionStepItem.stepID (Runtime property descriptor)
- gui.veh_post_progression.models.progression.PostProgressionStepItem — INHERITS → gui.veh_post_progression.models.purchase.PurchaseProvider (Runtime class __bases__)
- gui.veh_post_progression.models.progression.UnorederdStepsIterator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.veh_post_progression.models.progression.VehicleState — DECLARES_METHOD → gui.veh_post_progression.models.progression.VehicleState._VehicleState__getDefaultDisabledSwitchesState (Runtime class dictionary)
- gui.veh_post_progression.models.progression.VehicleState — DECLARES_METHOD → gui.veh_post_progression.models.progression.VehicleState._VehicleState__getDefaultFeaturesState (Runtime class dictionary)
- gui.veh_post_progression.models.progression.VehicleState — DECLARES_METHOD → gui.veh_post_progression.models.progression.VehicleState._VehicleState__getDefaultPairsState (Runtime class dictionary)
- gui.veh_post_progression.models.progression.VehicleState — DECLARES_METHOD → gui.veh_post_progression.models.progression.VehicleState._VehicleState__getDefaultUnlocksState (Runtime class dictionary)
- gui.veh_post_progression.models.progression.VehicleState — DECLARES_METHOD → gui.veh_post_progression.models.progression.VehicleState.addDisabledSwitch (Runtime class dictionary)
- gui.veh_post_progression.models.progression.VehicleState — DECLARES_METHOD → gui.veh_post_progression.models.progression.VehicleState.addFeature (Runtime class dictionary)
- gui.veh_post_progression.models.progression.VehicleState — DECLARES_METHOD → gui.veh_post_progression.models.progression.VehicleState.addUnlock (Runtime class dictionary)
- gui.veh_post_progression.models.progression.VehicleState — DECLARES_METHOD → gui.veh_post_progression.models.progression.VehicleState.clean (Runtime class dictionary)
- gui.veh_post_progression.models.progression.VehicleState — DECLARES_METHOD → gui.veh_post_progression.models.progression.VehicleState.getDefaultState (Runtime class dictionary)
- gui.veh_post_progression.models.progression.VehicleState — DECLARES_METHOD → gui.veh_post_progression.models.progression.VehicleState.getPair (Runtime class dictionary)
- gui.veh_post_progression.models.progression.VehicleState — DECLARES_METHOD → gui.veh_post_progression.models.progression.VehicleState.hasFeature (Runtime class dictionary)
- gui.veh_post_progression.models.progression.VehicleState — DECLARES_METHOD → gui.veh_post_progression.models.progression.VehicleState.isEmpty (Runtime class dictionary)
- gui.veh_post_progression.models.progression.VehicleState — DECLARES_METHOD → gui.veh_post_progression.models.progression.VehicleState.isResearchedTree (Runtime class dictionary)
- gui.veh_post_progression.models.progression.VehicleState — DECLARES_METHOD → gui.veh_post_progression.models.progression.VehicleState.isSwitchDisabled (Runtime class dictionary)
- gui.veh_post_progression.models.progression.VehicleState — DECLARES_METHOD → gui.veh_post_progression.models.progression.VehicleState.isUnlocked (Runtime class dictionary)
- gui.veh_post_progression.models.progression.VehicleState — DECLARES_METHOD → gui.veh_post_progression.models.progression.VehicleState.removeDisabledSwitch (Runtime class dictionary)
- gui.veh_post_progression.models.progression.VehicleState — DECLARES_METHOD → gui.veh_post_progression.models.progression.VehicleState.removeFeature (Runtime class dictionary)
- gui.veh_post_progression.models.progression.VehicleState — DECLARES_METHOD → gui.veh_post_progression.models.progression.VehicleState.removePair (Runtime class dictionary)
- gui.veh_post_progression.models.progression.VehicleState — DECLARES_METHOD → gui.veh_post_progression.models.progression.VehicleState.removeUnlock (Runtime class dictionary)
- gui.veh_post_progression.models.progression.VehicleState — DECLARES_METHOD → gui.veh_post_progression.models.progression.VehicleState.setPair (Runtime class dictionary)
- gui.veh_post_progression.models.progression.VehicleState — DECLARES_METHOD → gui.veh_post_progression.models.progression.VehicleState.toActionCDs (Runtime class dictionary)
- gui.veh_post_progression.models.progression.VehicleState — DECLARES_METHOD → gui.veh_post_progression.models.progression.VehicleState.toBattleActionCDsPack (Runtime class dictionary)
- gui.veh_post_progression.models.progression.VehicleState — DECLARES_METHOD → gui.veh_post_progression.models.progression.VehicleState.toRawData (Runtime class dictionary)
- gui.veh_post_progression.models.progression.VehicleState — DECLARES_METHOD → gui.veh_post_progression.models.progression.VehicleState.toggleSwitchLayout (Runtime class dictionary)
- gui.veh_post_progression.models.progression.VehicleState — DECLARES_PROPERTY → gui.veh_post_progression.models.progression.VehicleState.disabledSwitches (Runtime property descriptor)
- gui.veh_post_progression.models.progression.VehicleState — DECLARES_PROPERTY → gui.veh_post_progression.models.progression.VehicleState.features (Runtime property descriptor)
- gui.veh_post_progression.models.progression.VehicleState — DECLARES_PROPERTY → gui.veh_post_progression.models.progression.VehicleState.pairs (Runtime property descriptor)
- gui.veh_post_progression.models.progression.VehicleState — DECLARES_PROPERTY → gui.veh_post_progression.models.progression.VehicleState.unlocks (Runtime property descriptor)
- gui.veh_post_progression.models.progression.VehicleState — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.veh_post_progression.models.progression — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.veh_post_progression.models.progression — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.veh_post_progression.models.progression — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:48:39Z | runtime_introspection | Read-only REPL inventory: 116 symbols and 113 relationships.
