# gui.shared.compat_vehicles_cache runtime API

- Module: gui.shared.compat_vehicles_cache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:59Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### gui.shared.compat_vehicles_cache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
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
  "attribute_count": 18, 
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
  "owner_class": "gui.shared.compat_vehicles_cache.CompatVehiclesCache"
}

### gui.shared.compat_vehicles_cache.CompatVehiclesCache._CompatVehiclesCache__invalidateCompatCache

- Kind: method
- Signature: (self, proxy, addedVehicle, removedVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.compat_vehicles_cache.CompatVehiclesCache"
}

### gui.shared.compat_vehicles_cache.CompatVehiclesCache._CompatVehiclesCache__invalidateFittedCache

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.compat_vehicles_cache.CompatVehiclesCache"
}

### gui.shared.compat_vehicles_cache.CompatVehiclesCache._CompatVehiclesCache__removeCacheForVehicle

- Kind: method
- Signature: (self, vehicleIntCD, collectItems)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.compat_vehicles_cache.CompatVehiclesCache"
}

### gui.shared.compat_vehicles_cache.CompatVehiclesCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.compat_vehicles_cache.CompatVehiclesCache"
}

### gui.shared.compat_vehicles_cache.CompatVehiclesCache.getCompatCache

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.compat_vehicles_cache.CompatVehiclesCache"
}

### gui.shared.compat_vehicles_cache.CompatVehiclesCache.getFittedCache

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.compat_vehicles_cache.CompatVehiclesCache"
}

### gui.shared.compat_vehicles_cache.CompatVehiclesCache.invalidateData

- Kind: method
- Signature: (self, proxy, invalidItems)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.compat_vehicles_cache.CompatVehiclesCache"
}

### gui.shared.compat_vehicles_cache.CompatVehiclesCache.invalidateFullData

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.compat_vehicles_cache.CompatVehiclesCache"
}

### gui.shared.compat_vehicles_cache.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 55, 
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
  "attribute_count": 12, 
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
  "owner_class": "gui.shared.compat_vehicles_cache.IItemsCache"
}

### gui.shared.compat_vehicles_cache.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.compat_vehicles_cache.IItemsCache"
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
  "owner_class": "gui.shared.compat_vehicles_cache.IItemsCache"
}

### gui.shared.compat_vehicles_cache.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.compat_vehicles_cache.IItemsCache"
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
  "attribute_count": 41, 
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
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA"
}

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA"
}

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA"
}

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA"
}

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA"
}

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA"
}

### gui.shared.compat_vehicles_cache.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.compat_vehicles_cache.REQ_CRITERIA"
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
  "attribute_count": 9, 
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
  "callable": true
}

### gui.shared.compat_vehicles_cache.itervalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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

- 2026-12-13T12:29:59Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 29 relationships.
