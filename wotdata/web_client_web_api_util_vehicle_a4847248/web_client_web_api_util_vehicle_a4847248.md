# web.client_web_api.util.vehicle runtime API

- Module: web.client_web_api.util.vehicle
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:11Z
- Symbols: 48
- Resources: 0

## Runtime symbols

### web.client_web_api.util.vehicle

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "C2WHandler", 
    "CACHE_SYNC_REASON", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "IVehicleComparisonBasket", 
    "VehicleCompareEventHandler", 
    "VehicleStateEventHandler", 
    "absolute_import", 
    "c2w", 
    "dependency"
  ]
}

### web.client_web_api.util.vehicle.C2WHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_C2WHandler__cachePrevious", 
    "_C2WHandler__hashedEvent", 
    "_C2WHandler__isDuplicate", 
    "_sendWebEvent", 
    "fini", 
    "init", 
    "preventIdentical"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.client_web_api.util.vehicle.C2WHandler._C2WHandler__cachePrevious

- Kind: method
- Signature: (self, eTime, eType, eData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.util.vehicle.C2WHandler"
}

### web.client_web_api.util.vehicle.C2WHandler._C2WHandler__hashedEvent

- Kind: method
- Signature: (webEvent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.util.vehicle.C2WHandler"
}

### web.client_web_api.util.vehicle.C2WHandler._C2WHandler__isDuplicate

- Kind: method
- Signature: (self, eTime, eType, eData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.util.vehicle.C2WHandler"
}

### web.client_web_api.util.vehicle.C2WHandler._sendWebEvent

- Kind: method
- Signature: (self, webEvent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.util.vehicle.C2WHandler"
}

### web.client_web_api.util.vehicle.C2WHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.util.vehicle.C2WHandler"
}

### web.client_web_api.util.vehicle.C2WHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.util.vehicle.C2WHandler"
}

### web.client_web_api.util.vehicle.C2WHandler.preventIdentical

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.util.vehicle.C2WHandler"
}

### web.client_web_api.util.vehicle.CACHE_SYNC_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.client_web_api.util.vehicle.GUI_ITEM_TYPE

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

### web.client_web_api.util.vehicle.IItemsCache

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

### web.client_web_api.util.vehicle.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.util.vehicle.IItemsCache"
}

### web.client_web_api.util.vehicle.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.util.vehicle.IItemsCache"
}

### web.client_web_api.util.vehicle.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.util.vehicle.IItemsCache"
}

### web.client_web_api.util.vehicle.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.util.vehicle.IItemsCache"
}

### web.client_web_api.util.vehicle.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.util.vehicle.IItemsCache"
}

### web.client_web_api.util.vehicle.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.util.vehicle.IItemsCache"
}

### web.client_web_api.util.vehicle.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.util.vehicle.IItemsCache"
}

### web.client_web_api.util.vehicle.IVehicleComparisonBasket

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "addVehicle", 
    "addVehicles", 
    "applyNewParameters", 
    "cloneVehicle", 
    "getVehicleAt", 
    "getVehiclesCDs", 
    "getVehiclesCount", 
    "getVehiclesPropertiesIter", 
    "isAvailable", 
    "isEnabled", 
    "isFull", 
    "isLocked", 
    "isReadyToAdd", 
    "maxVehiclesToCompare", 
    "onChange", 
    "onNationChange", 
    "onParametersChange", 
    "onSwitchChange", 
    "removeAllVehicles", 
    "removeVehicleByIdx", 
    "revertVehicleByIdx", 
    "writeCache"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### web.client_web_api.util.vehicle.IVehicleComparisonBasket.addVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.util.vehicle.IVehicleComparisonBasket"
}

### web.client_web_api.util.vehicle.IVehicleComparisonBasket.addVehicles

- Kind: method
- Signature: (self, vehCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.util.vehicle.IVehicleComparisonBasket"
}

### web.client_web_api.util.vehicle.IVehicleComparisonBasket.applyNewParameters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.util.vehicle.IVehicleComparisonBasket"
}

### web.client_web_api.util.vehicle.IVehicleComparisonBasket.cloneVehicle

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.util.vehicle.IVehicleComparisonBasket"
}

### web.client_web_api.util.vehicle.IVehicleComparisonBasket.getVehicleAt

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.util.vehicle.IVehicleComparisonBasket"
}

### web.client_web_api.util.vehicle.IVehicleComparisonBasket.getVehiclesCDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.util.vehicle.IVehicleComparisonBasket"
}

### web.client_web_api.util.vehicle.IVehicleComparisonBasket.getVehiclesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.util.vehicle.IVehicleComparisonBasket"
}

### web.client_web_api.util.vehicle.IVehicleComparisonBasket.getVehiclesPropertiesIter

- Kind: method
- Signature: (self, getter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.util.vehicle.IVehicleComparisonBasket"
}

### web.client_web_api.util.vehicle.IVehicleComparisonBasket.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.util.vehicle.IVehicleComparisonBasket"
}

### web.client_web_api.util.vehicle.IVehicleComparisonBasket.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.util.vehicle.IVehicleComparisonBasket"
}

### web.client_web_api.util.vehicle.IVehicleComparisonBasket.isFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.util.vehicle.IVehicleComparisonBasket"
}

### web.client_web_api.util.vehicle.IVehicleComparisonBasket.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.util.vehicle.IVehicleComparisonBasket"
}

### web.client_web_api.util.vehicle.IVehicleComparisonBasket.isReadyToAdd

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.util.vehicle.IVehicleComparisonBasket"
}

### web.client_web_api.util.vehicle.IVehicleComparisonBasket.maxVehiclesToCompare

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.client_web_api.util.vehicle.IVehicleComparisonBasket"
}

### web.client_web_api.util.vehicle.IVehicleComparisonBasket.removeAllVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.util.vehicle.IVehicleComparisonBasket"
}

### web.client_web_api.util.vehicle.IVehicleComparisonBasket.removeVehicleByIdx

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.util.vehicle.IVehicleComparisonBasket"
}

### web.client_web_api.util.vehicle.IVehicleComparisonBasket.revertVehicleByIdx

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.util.vehicle.IVehicleComparisonBasket"
}

### web.client_web_api.util.vehicle.IVehicleComparisonBasket.writeCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.util.vehicle.IVehicleComparisonBasket"
}

### web.client_web_api.util.vehicle.VehicleCompareEventHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_VehicleCompareEventHandler__comparisonBasket", 
    "_VehicleCompareEventHandler__onComparisonBasketChange", 
    "fini", 
    "init"
  ], 
  "bases": [
    "web.client_web_api.api.C2WHandler"
  ]
}

### web.client_web_api.util.vehicle.VehicleCompareEventHandler._VehicleCompareEventHandler__onComparisonBasketChange

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.util.vehicle.VehicleCompareEventHandler"
}

### web.client_web_api.util.vehicle.VehicleCompareEventHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.util.vehicle.VehicleCompareEventHandler"
}

### web.client_web_api.util.vehicle.VehicleCompareEventHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.util.vehicle.VehicleCompareEventHandler"
}

### web.client_web_api.util.vehicle.VehicleStateEventHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_VehicleStateEventHandler__itemsCache", 
    "_VehicleStateEventHandler__onVehicleStateChanged", 
    "_VehicleStateEventHandler__sendVehicleState", 
    "fini", 
    "init"
  ], 
  "bases": [
    "web.client_web_api.api.C2WHandler"
  ]
}

### web.client_web_api.util.vehicle.VehicleStateEventHandler._VehicleStateEventHandler__onVehicleStateChanged

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.util.vehicle.VehicleStateEventHandler"
}

### web.client_web_api.util.vehicle.VehicleStateEventHandler._VehicleStateEventHandler__sendVehicleState

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.util.vehicle.VehicleStateEventHandler"
}

### web.client_web_api.util.vehicle.VehicleStateEventHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.util.vehicle.VehicleStateEventHandler"
}

### web.client_web_api.util.vehicle.VehicleStateEventHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.client_web_api.util.vehicle.VehicleStateEventHandler"
}

### web.client_web_api.util.vehicle.c2w

- Kind: function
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

- web.client_web_api.util.vehicle.C2WHandler — DECLARES_METHOD → web.client_web_api.util.vehicle.C2WHandler._C2WHandler__cachePrevious (Runtime class dictionary)
- web.client_web_api.util.vehicle.C2WHandler — DECLARES_METHOD → web.client_web_api.util.vehicle.C2WHandler._C2WHandler__hashedEvent (Runtime class dictionary)
- web.client_web_api.util.vehicle.C2WHandler — DECLARES_METHOD → web.client_web_api.util.vehicle.C2WHandler._C2WHandler__isDuplicate (Runtime class dictionary)
- web.client_web_api.util.vehicle.C2WHandler — DECLARES_METHOD → web.client_web_api.util.vehicle.C2WHandler._sendWebEvent (Runtime class dictionary)
- web.client_web_api.util.vehicle.C2WHandler — DECLARES_METHOD → web.client_web_api.util.vehicle.C2WHandler.fini (Runtime class dictionary)
- web.client_web_api.util.vehicle.C2WHandler — DECLARES_METHOD → web.client_web_api.util.vehicle.C2WHandler.init (Runtime class dictionary)
- web.client_web_api.util.vehicle.C2WHandler — DECLARES_PROPERTY → web.client_web_api.util.vehicle.C2WHandler.preventIdentical (Runtime property descriptor)
- web.client_web_api.util.vehicle.C2WHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- web.client_web_api.util.vehicle.CACHE_SYNC_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- web.client_web_api.util.vehicle.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.client_web_api.util.vehicle.IItemsCache — DECLARES_METHOD → web.client_web_api.util.vehicle.IItemsCache.fini (Runtime class dictionary)
- web.client_web_api.util.vehicle.IItemsCache — DECLARES_METHOD → web.client_web_api.util.vehicle.IItemsCache.init (Runtime class dictionary)
- web.client_web_api.util.vehicle.IItemsCache — DECLARES_METHOD → web.client_web_api.util.vehicle.IItemsCache.onDisconnected (Runtime class dictionary)
- web.client_web_api.util.vehicle.IItemsCache — DECLARES_METHOD → web.client_web_api.util.vehicle.IItemsCache.update (Runtime class dictionary)
- web.client_web_api.util.vehicle.IItemsCache — DECLARES_PROPERTY → web.client_web_api.util.vehicle.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- web.client_web_api.util.vehicle.IItemsCache — DECLARES_PROPERTY → web.client_web_api.util.vehicle.IItemsCache.items (Runtime property descriptor)
- web.client_web_api.util.vehicle.IItemsCache — DECLARES_PROPERTY → web.client_web_api.util.vehicle.IItemsCache.waitForSync (Runtime property descriptor)
- web.client_web_api.util.vehicle.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- web.client_web_api.util.vehicle.IVehicleComparisonBasket — DECLARES_METHOD → web.client_web_api.util.vehicle.IVehicleComparisonBasket.addVehicle (Runtime class dictionary)
- web.client_web_api.util.vehicle.IVehicleComparisonBasket — DECLARES_METHOD → web.client_web_api.util.vehicle.IVehicleComparisonBasket.addVehicles (Runtime class dictionary)
- web.client_web_api.util.vehicle.IVehicleComparisonBasket — DECLARES_METHOD → web.client_web_api.util.vehicle.IVehicleComparisonBasket.applyNewParameters (Runtime class dictionary)
- web.client_web_api.util.vehicle.IVehicleComparisonBasket — DECLARES_METHOD → web.client_web_api.util.vehicle.IVehicleComparisonBasket.cloneVehicle (Runtime class dictionary)
- web.client_web_api.util.vehicle.IVehicleComparisonBasket — DECLARES_METHOD → web.client_web_api.util.vehicle.IVehicleComparisonBasket.getVehicleAt (Runtime class dictionary)
- web.client_web_api.util.vehicle.IVehicleComparisonBasket — DECLARES_METHOD → web.client_web_api.util.vehicle.IVehicleComparisonBasket.getVehiclesCDs (Runtime class dictionary)
- web.client_web_api.util.vehicle.IVehicleComparisonBasket — DECLARES_METHOD → web.client_web_api.util.vehicle.IVehicleComparisonBasket.getVehiclesCount (Runtime class dictionary)
- web.client_web_api.util.vehicle.IVehicleComparisonBasket — DECLARES_METHOD → web.client_web_api.util.vehicle.IVehicleComparisonBasket.getVehiclesPropertiesIter (Runtime class dictionary)
- web.client_web_api.util.vehicle.IVehicleComparisonBasket — DECLARES_METHOD → web.client_web_api.util.vehicle.IVehicleComparisonBasket.isAvailable (Runtime class dictionary)
- web.client_web_api.util.vehicle.IVehicleComparisonBasket — DECLARES_METHOD → web.client_web_api.util.vehicle.IVehicleComparisonBasket.isEnabled (Runtime class dictionary)
- web.client_web_api.util.vehicle.IVehicleComparisonBasket — DECLARES_METHOD → web.client_web_api.util.vehicle.IVehicleComparisonBasket.isFull (Runtime class dictionary)
- web.client_web_api.util.vehicle.IVehicleComparisonBasket — DECLARES_METHOD → web.client_web_api.util.vehicle.IVehicleComparisonBasket.isReadyToAdd (Runtime class dictionary)
- web.client_web_api.util.vehicle.IVehicleComparisonBasket — DECLARES_METHOD → web.client_web_api.util.vehicle.IVehicleComparisonBasket.removeAllVehicles (Runtime class dictionary)
- web.client_web_api.util.vehicle.IVehicleComparisonBasket — DECLARES_METHOD → web.client_web_api.util.vehicle.IVehicleComparisonBasket.removeVehicleByIdx (Runtime class dictionary)
- web.client_web_api.util.vehicle.IVehicleComparisonBasket — DECLARES_METHOD → web.client_web_api.util.vehicle.IVehicleComparisonBasket.revertVehicleByIdx (Runtime class dictionary)
- web.client_web_api.util.vehicle.IVehicleComparisonBasket — DECLARES_METHOD → web.client_web_api.util.vehicle.IVehicleComparisonBasket.writeCache (Runtime class dictionary)
- web.client_web_api.util.vehicle.IVehicleComparisonBasket — DECLARES_PROPERTY → web.client_web_api.util.vehicle.IVehicleComparisonBasket.isLocked (Runtime property descriptor)
- web.client_web_api.util.vehicle.IVehicleComparisonBasket — DECLARES_PROPERTY → web.client_web_api.util.vehicle.IVehicleComparisonBasket.maxVehiclesToCompare (Runtime property descriptor)
- web.client_web_api.util.vehicle.IVehicleComparisonBasket — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.client_web_api.util.vehicle.VehicleCompareEventHandler — DECLARES_METHOD → web.client_web_api.util.vehicle.VehicleCompareEventHandler._VehicleCompareEventHandler__onComparisonBasketChange (Runtime class dictionary)
- web.client_web_api.util.vehicle.VehicleCompareEventHandler — DECLARES_METHOD → web.client_web_api.util.vehicle.VehicleCompareEventHandler.fini (Runtime class dictionary)
- web.client_web_api.util.vehicle.VehicleCompareEventHandler — DECLARES_METHOD → web.client_web_api.util.vehicle.VehicleCompareEventHandler.init (Runtime class dictionary)
- web.client_web_api.util.vehicle.VehicleCompareEventHandler — INHERITS → web.client_web_api.api.C2WHandler (Runtime class __bases__)
- web.client_web_api.util.vehicle.VehicleStateEventHandler — DECLARES_METHOD → web.client_web_api.util.vehicle.VehicleStateEventHandler._VehicleStateEventHandler__onVehicleStateChanged (Runtime class dictionary)
- web.client_web_api.util.vehicle.VehicleStateEventHandler — DECLARES_METHOD → web.client_web_api.util.vehicle.VehicleStateEventHandler._VehicleStateEventHandler__sendVehicleState (Runtime class dictionary)
- web.client_web_api.util.vehicle.VehicleStateEventHandler — DECLARES_METHOD → web.client_web_api.util.vehicle.VehicleStateEventHandler.fini (Runtime class dictionary)
- web.client_web_api.util.vehicle.VehicleStateEventHandler — DECLARES_METHOD → web.client_web_api.util.vehicle.VehicleStateEventHandler.init (Runtime class dictionary)
- web.client_web_api.util.vehicle.VehicleStateEventHandler — INHERITS → web.client_web_api.api.C2WHandler (Runtime class __bases__)
- web.client_web_api.util.vehicle — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:11Z | runtime_introspection | Read-only REPL inventory: 48 symbols and 47 relationships.
