# gui.prb_control.entities.base.unit.vehicles_watcher runtime API

- Module: gui.prb_control.entities.base.unit.vehicles_watcher
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:49Z
- Symbols: 39
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.base.unit.vehicles_watcher

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "AssignUnitCtx", 
    "IIGRController", 
    "IItemsCache", 
    "IRentalsController", 
    "REQ_CRITERIA", 
    "UNIT_SLOT", 
    "UnitVehiclesWatcher", 
    "dependency", 
    "g_clientUpdateManager", 
    "getAccountDatabaseID"
  ]
}

### gui.prb_control.entities.base.unit.vehicles_watcher.AssignUnitCtx

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_AssignUnitCtx__pID", 
    "_AssignUnitCtx__slotIdx", 
    "getPlayerID", 
    "getRequestType", 
    "getSlotIdx", 
    "isRemove"
  ], 
  "bases": [
    "gui.prb_control.entities.base.unit.ctx.UnitRequestCtx"
  ]
}

### gui.prb_control.entities.base.unit.vehicles_watcher.AssignUnitCtx.getPlayerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.AssignUnitCtx"
}

### gui.prb_control.entities.base.unit.vehicles_watcher.AssignUnitCtx.getRequestType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.AssignUnitCtx"
}

### gui.prb_control.entities.base.unit.vehicles_watcher.AssignUnitCtx.getSlotIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.AssignUnitCtx"
}

### gui.prb_control.entities.base.unit.vehicles_watcher.AssignUnitCtx.isRemove

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.AssignUnitCtx"
}

### gui.prb_control.entities.base.unit.vehicles_watcher.IIGRController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getRoomType", 
    "getXPFactor", 
    "onIgrTypeChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.prb_control.entities.base.unit.vehicles_watcher.IIGRController.getRoomType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.IIGRController"
}

### gui.prb_control.entities.base.unit.vehicles_watcher.IIGRController.getXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.IIGRController"
}

### gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache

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

### gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache"
}

### gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache"
}

### gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache"
}

### gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache"
}

### gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache"
}

### gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache"
}

### gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache"
}

### gui.prb_control.entities.base.unit.vehicles_watcher.IRentalsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "filterRentPackages", 
    "getRentPackagesInfo", 
    "getRentPriceOfPackage", 
    "onRentChangeNotify"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.prb_control.entities.base.unit.vehicles_watcher.IRentalsController.filterRentPackages

- Kind: method
- Signature: (self, rentPrices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.IRentalsController"
}

### gui.prb_control.entities.base.unit.vehicles_watcher.IRentalsController.getRentPackagesInfo

- Kind: method
- Signature: (self, rentPrices, currentRentInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.IRentalsController"
}

### gui.prb_control.entities.base.unit.vehicles_watcher.IRentalsController.getRentPriceOfPackage

- Kind: method
- Signature: (self, vehicle, rentType, packageID, package)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.IRentalsController"
}

### gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA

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

### gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA"
}

### gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA"
}

### gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA"
}

### gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA"
}

### gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA"
}

### gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA"
}

### gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA"
}

### gui.prb_control.entities.base.unit.vehicles_watcher.UNIT_SLOT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ANY", 
    "REMOVE"
  ], 
  "bases": []
}

### gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_UnitVehiclesWatcher__onIgrRoomChanged", 
    "_UnitVehiclesWatcher__onRentUpdated", 
    "_UnitVehiclesWatcher__onVehiclesUpdated", 
    "fini", 
    "igrCtrl", 
    "init", 
    "itemsCache", 
    "rentals", 
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher._UnitVehiclesWatcher__onIgrRoomChanged

- Kind: method
- Signature: (self, roomType, xpFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher"
}

### gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher._UnitVehiclesWatcher__onRentUpdated

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher"
}

### gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher._UnitVehiclesWatcher__onVehiclesUpdated

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher"
}

### gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher"
}

### gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher"
}

### gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher.validate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher"
}

### gui.prb_control.entities.base.unit.vehicles_watcher.g_clientUpdateManager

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

### gui.prb_control.entities.base.unit.vehicles_watcher.getAccountDatabaseID

- Kind: function
- Signature: ()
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

- gui.prb_control.entities.base.unit.vehicles_watcher.AssignUnitCtx — DECLARES_METHOD → gui.prb_control.entities.base.unit.vehicles_watcher.AssignUnitCtx.getPlayerID (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.AssignUnitCtx — DECLARES_METHOD → gui.prb_control.entities.base.unit.vehicles_watcher.AssignUnitCtx.getRequestType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.AssignUnitCtx — DECLARES_METHOD → gui.prb_control.entities.base.unit.vehicles_watcher.AssignUnitCtx.getSlotIdx (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.AssignUnitCtx — DECLARES_METHOD → gui.prb_control.entities.base.unit.vehicles_watcher.AssignUnitCtx.isRemove (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.AssignUnitCtx — INHERITS → gui.prb_control.entities.base.unit.ctx.UnitRequestCtx (Runtime class __bases__)
- gui.prb_control.entities.base.unit.vehicles_watcher.IIGRController — DECLARES_METHOD → gui.prb_control.entities.base.unit.vehicles_watcher.IIGRController.getRoomType (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.IIGRController — DECLARES_METHOD → gui.prb_control.entities.base.unit.vehicles_watcher.IIGRController.getXPFactor (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.IIGRController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache — DECLARES_METHOD → gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache.fini (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache — DECLARES_METHOD → gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache.init (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache — DECLARES_METHOD → gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache — DECLARES_METHOD → gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache.update (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache.items (Runtime property descriptor)
- gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache — DECLARES_PROPERTY → gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache.waitForSync (Runtime property descriptor)
- gui.prb_control.entities.base.unit.vehicles_watcher.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.prb_control.entities.base.unit.vehicles_watcher.IRentalsController — DECLARES_METHOD → gui.prb_control.entities.base.unit.vehicles_watcher.IRentalsController.filterRentPackages (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.IRentalsController — DECLARES_METHOD → gui.prb_control.entities.base.unit.vehicles_watcher.IRentalsController.getRentPackagesInfo (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.IRentalsController — DECLARES_METHOD → gui.prb_control.entities.base.unit.vehicles_watcher.IRentalsController.getRentPriceOfPackage (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.IRentalsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA — DECLARES_METHOD → gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher._UnitVehiclesWatcher__onIgrRoomChanged (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher._UnitVehiclesWatcher__onRentUpdated (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher._UnitVehiclesWatcher__onVehiclesUpdated (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher.fini (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher.init (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher — DECLARES_METHOD → gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher.validate (Runtime class dictionary)
- gui.prb_control.entities.base.unit.vehicles_watcher.UnitVehiclesWatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.prb_control.entities.base.unit.vehicles_watcher — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.prb_control.entities.base.unit.vehicles_watcher — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:49Z | runtime_introspection | Read-only REPL inventory: 39 symbols and 37 relationships.
