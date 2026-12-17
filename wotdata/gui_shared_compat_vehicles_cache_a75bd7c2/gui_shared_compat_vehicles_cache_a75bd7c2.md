# gui.shared.compat_vehicles_cache runtime API

- Module: gui.shared.compat_vehicles_cache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:44:38Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### gui.shared.compat_vehicles_cache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CompatVehiclesCache", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "REQ_CRITERIA", 
    "absolute_import", 
    "defaultdict", 
    "getItemsByType", 
    "itervalues", 
    "typing"
  ]
}

### gui.shared.compat_vehicles_cache.CompatVehiclesCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_COMPAT_TYPES", 
    "_CompatVehiclesCache__addCacheForVehicle", 
    "_CompatVehiclesCache__compatCache", 
    "_CompatVehiclesCache__fittedCache", 
    "_CompatVehiclesCache__invVehicles", 
    "_CompatVehiclesCache__invalidateCompatCache", 
    "_CompatVehiclesCache__invalidateFittedCache", 
    "_CompatVehiclesCache__removeCacheForVehicle", 
    "_FITTED_TYPES", 
    "clear", 
    "getCompatCache", 
    "getFittedCache", 
    "invalidateData", 
    "invalidateFullData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.compat_vehicles_cache.CompatVehiclesCache._CompatVehiclesCache__addCacheForVehicle

- Kind: method
- Signature: (self, vehicle, collectItems)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.compat_vehicles_cache.CompatVehiclesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "collectItems"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/compat_vehicles_cache.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.compat_vehicles_cache.CompatVehiclesCache._CompatVehiclesCache__invalidateCompatCache

- Kind: method
- Signature: (self, proxy, addedVehicle, removedVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.compat_vehicles_cache.CompatVehiclesCache", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "proxy", 
      "addedVehicle", 
      "removedVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/compat_vehicles_cache.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.compat_vehicles_cache.CompatVehiclesCache._CompatVehiclesCache__invalidateFittedCache

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.compat_vehicles_cache.CompatVehiclesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/compat_vehicles_cache.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.compat_vehicles_cache.CompatVehiclesCache._CompatVehiclesCache__removeCacheForVehicle

- Kind: method
- Signature: (self, vehicleIntCD, collectItems)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.compat_vehicles_cache.CompatVehiclesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleIntCD", 
      "collectItems"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/compat_vehicles_cache.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.compat_vehicles_cache.CompatVehiclesCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.compat_vehicles_cache.CompatVehiclesCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/compat_vehicles_cache.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.compat_vehicles_cache.CompatVehiclesCache.getCompatCache

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.compat_vehicles_cache.CompatVehiclesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/compat_vehicles_cache.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.compat_vehicles_cache.CompatVehiclesCache.getFittedCache

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.compat_vehicles_cache.CompatVehiclesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/compat_vehicles_cache.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.compat_vehicles_cache.CompatVehiclesCache.invalidateData

- Kind: method
- Signature: (self, proxy, invalidItems)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.compat_vehicles_cache.CompatVehiclesCache", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "invalidItems"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/compat_vehicles_cache.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.compat_vehicles_cache.CompatVehiclesCache.invalidateFullData

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.compat_vehicles_cache.CompatVehiclesCache", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/compat_vehicles_cache.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.compat_vehicles_cache.GUI_ITEM_TYPE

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

### gui.shared.compat_vehicles_cache.IItemsCache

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

### gui.shared.compat_vehicles_cache.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.compat_vehicles_cache.IItemsCache"
}

### gui.shared.compat_vehicles_cache.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.compat_vehicles_cache.IItemsCache", 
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

### gui.shared.compat_vehicles_cache.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.compat_vehicles_cache.IItemsCache", 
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

### gui.shared.compat_vehicles_cache.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.compat_vehicles_cache.IItemsCache"
}

### gui.shared.compat_vehicles_cache.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.compat_vehicles_cache.IItemsCache", 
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

### gui.shared.compat_vehicles_cache.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.compat_vehicles_cache.IItemsCache", 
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

### gui.shared.compat_vehicles_cache.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.compat_vehicles_cache.IItemsCache"
}

### gui.shared.compat_vehicles_cache.REQ_CRITERIA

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

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA", 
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

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA", 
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

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA", 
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

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA", 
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

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA", 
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

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA", 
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

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA", 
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

### gui.shared.compat_vehicles_cache.defaultdict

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

### gui.shared.compat_vehicles_cache.getItemsByType

- Kind: function
- Signature: (itemType, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "itemType", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/compat_vehicles_cache.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.compat_vehicles_cache.itervalues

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
    "first_line": 328, 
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

- gui.shared.compat_vehicles_cache.CompatVehiclesCache — DECLARES_METHOD → gui.shared.compat_vehicles_cache.CompatVehiclesCache._CompatVehiclesCache__addCacheForVehicle (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.CompatVehiclesCache — DECLARES_METHOD → gui.shared.compat_vehicles_cache.CompatVehiclesCache._CompatVehiclesCache__invalidateCompatCache (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.CompatVehiclesCache — DECLARES_METHOD → gui.shared.compat_vehicles_cache.CompatVehiclesCache._CompatVehiclesCache__invalidateFittedCache (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.CompatVehiclesCache — DECLARES_METHOD → gui.shared.compat_vehicles_cache.CompatVehiclesCache._CompatVehiclesCache__removeCacheForVehicle (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.CompatVehiclesCache — DECLARES_METHOD → gui.shared.compat_vehicles_cache.CompatVehiclesCache.clear (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.CompatVehiclesCache — DECLARES_METHOD → gui.shared.compat_vehicles_cache.CompatVehiclesCache.getCompatCache (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.CompatVehiclesCache — DECLARES_METHOD → gui.shared.compat_vehicles_cache.CompatVehiclesCache.getFittedCache (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.CompatVehiclesCache — DECLARES_METHOD → gui.shared.compat_vehicles_cache.CompatVehiclesCache.invalidateData (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.CompatVehiclesCache — DECLARES_METHOD → gui.shared.compat_vehicles_cache.CompatVehiclesCache.invalidateFullData (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.CompatVehiclesCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.compat_vehicles_cache.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.compat_vehicles_cache.IItemsCache — DECLARES_METHOD → gui.shared.compat_vehicles_cache.IItemsCache.fini (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.IItemsCache — DECLARES_METHOD → gui.shared.compat_vehicles_cache.IItemsCache.init (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.IItemsCache — DECLARES_METHOD → gui.shared.compat_vehicles_cache.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.IItemsCache — DECLARES_METHOD → gui.shared.compat_vehicles_cache.IItemsCache.update (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.IItemsCache — DECLARES_PROPERTY → gui.shared.compat_vehicles_cache.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.shared.compat_vehicles_cache.IItemsCache — DECLARES_PROPERTY → gui.shared.compat_vehicles_cache.IItemsCache.items (Runtime property descriptor)
- gui.shared.compat_vehicles_cache.IItemsCache — DECLARES_PROPERTY → gui.shared.compat_vehicles_cache.IItemsCache.waitForSync (Runtime property descriptor)
- gui.shared.compat_vehicles_cache.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.compat_vehicles_cache.REQ_CRITERIA — DECLARES_METHOD → gui.shared.compat_vehicles_cache.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.REQ_CRITERIA — DECLARES_METHOD → gui.shared.compat_vehicles_cache.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.REQ_CRITERIA — DECLARES_METHOD → gui.shared.compat_vehicles_cache.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.REQ_CRITERIA — DECLARES_METHOD → gui.shared.compat_vehicles_cache.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.REQ_CRITERIA — DECLARES_METHOD → gui.shared.compat_vehicles_cache.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.REQ_CRITERIA — DECLARES_METHOD → gui.shared.compat_vehicles_cache.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.REQ_CRITERIA — DECLARES_METHOD → gui.shared.compat_vehicles_cache.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.shared.compat_vehicles_cache.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.compat_vehicles_cache.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.shared.compat_vehicles_cache — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:44:38Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 29 relationships.
