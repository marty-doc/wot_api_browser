# holiday_ops.preview runtime API

- Module: holiday_ops.preview
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:24Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### holiday_ops.preview

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "IItemsCache", 
    "REQ_CRITERIA", 
    "_DEFAULT_VEH_ID", 
    "_getVehiclesForStylePreview", 
    "absolute_import", 
    "dependency", 
    "first", 
    "g_currentVehicle", 
    "getSingleVehicleForCustomization", 
    "getVehicleCDForPreview", 
    "getVehicleCDForShopPreview", 
    "viewvalues"
  ]
}

### holiday_ops.preview.IItemsCache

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

### holiday_ops.preview.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.preview.IItemsCache"
}

### holiday_ops.preview.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.preview.IItemsCache"
}

### holiday_ops.preview.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.preview.IItemsCache"
}

### holiday_ops.preview.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.preview.IItemsCache"
}

### holiday_ops.preview.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.preview.IItemsCache"
}

### holiday_ops.preview.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.preview.IItemsCache"
}

### holiday_ops.preview.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.preview.IItemsCache"
}

### holiday_ops.preview.REQ_CRITERIA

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

### holiday_ops.preview.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.preview.REQ_CRITERIA"
}

### holiday_ops.preview.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.preview.REQ_CRITERIA"
}

### holiday_ops.preview.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.preview.REQ_CRITERIA"
}

### holiday_ops.preview.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.preview.REQ_CRITERIA"
}

### holiday_ops.preview.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.preview.REQ_CRITERIA"
}

### holiday_ops.preview.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.preview.REQ_CRITERIA"
}

### holiday_ops.preview.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.preview.REQ_CRITERIA"
}

### holiday_ops.preview._DEFAULT_VEH_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops.preview._getVehiclesForStylePreview

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.preview.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.preview.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### holiday_ops.preview.getSingleVehicleForCustomization

- Kind: function
- Signature: (customization)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.preview.getVehicleCDForPreview

- Kind: function
- Signature: (style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.preview.getVehicleCDForShopPreview

- Kind: function
- Signature: (style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.preview.viewvalues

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

- holiday_ops.preview.IItemsCache — DECLARES_METHOD → holiday_ops.preview.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.preview.IItemsCache — DECLARES_METHOD → holiday_ops.preview.IItemsCache.init (Runtime class dictionary)
- holiday_ops.preview.IItemsCache — DECLARES_METHOD → holiday_ops.preview.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.preview.IItemsCache — DECLARES_METHOD → holiday_ops.preview.IItemsCache.update (Runtime class dictionary)
- holiday_ops.preview.IItemsCache — DECLARES_PROPERTY → holiday_ops.preview.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.preview.IItemsCache — DECLARES_PROPERTY → holiday_ops.preview.IItemsCache.items (Runtime property descriptor)
- holiday_ops.preview.IItemsCache — DECLARES_PROPERTY → holiday_ops.preview.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.preview.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.preview.REQ_CRITERIA — DECLARES_METHOD → holiday_ops.preview.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- holiday_ops.preview.REQ_CRITERIA — DECLARES_METHOD → holiday_ops.preview.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- holiday_ops.preview.REQ_CRITERIA — DECLARES_METHOD → holiday_ops.preview.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- holiday_ops.preview.REQ_CRITERIA — DECLARES_METHOD → holiday_ops.preview.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- holiday_ops.preview.REQ_CRITERIA — DECLARES_METHOD → holiday_ops.preview.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- holiday_ops.preview.REQ_CRITERIA — DECLARES_METHOD → holiday_ops.preview.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- holiday_ops.preview.REQ_CRITERIA — DECLARES_METHOD → holiday_ops.preview.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- holiday_ops.preview.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.preview — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- holiday_ops.preview — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:24Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 18 relationships.
