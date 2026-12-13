# skeletons.gui.shared runtime API

- Module: skeletons.gui.shared
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:04Z
- Symbols: 79
- Resources: 0

## Runtime symbols

### skeletons.gui.shared

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "Event", 
    "IItemsCache", 
    "IItemsRequester", 
    "absolute_import", 
    "gui_items", 
    "promo", 
    "requesters", 
    "utils"
  ]
}

### skeletons.gui.shared.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### skeletons.gui.shared.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.Event"
}

### skeletons.gui.shared.IItemsCache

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

### skeletons.gui.shared.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.IItemsCache"
}

### skeletons.gui.shared.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.IItemsCache"
}

### skeletons.gui.shared.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.IItemsCache"
}

### skeletons.gui.shared.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.IItemsCache"
}

### skeletons.gui.shared.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.IItemsCache"
}

### skeletons.gui.shared.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.IItemsCache"
}

### skeletons.gui.shared.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.IItemsCache"
}

### skeletons.gui.shared.IItemsRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 69, 
  "attribute_names": [
    "achievements20", 
    "anonymizer", 
    "badges", 
    "battlePass", 
    "battleRoyale", 
    "blueprints", 
    "challenges", 
    "doesVehicleExist", 
    "dossiers", 
    "epicMetaGame", 
    "festivity", 
    "freeTankmenBerthsCount", 
    "gameRestrictions", 
    "getAccountDossier", 
    "getBadgeByID", 
    "getBadges", 
    "getBattleRoyaleStats", 
    "getClanInfo", 
    "getCrewSkin", 
    "getDismissedTankmen", 
    "getDogTag", 
    "getInventoryTankmen", 
    "getInventoryTankmenRO", 
    "getItem", 
    "getItemByCD", 
    "getItems", 
    "getItemsAsync", 
    "getLayout", 
    "getLayoutState", 
    "getLayoutsVehicleCopy", 
    "getPreviousItem", 
    "getReceivedBadges", 
    "getServiceRecordCustomization", 
    "getStockVehicle", 
    "getStyles", 
    "getTankman", 
    "getTankmanDossier", 
    "getTankmen", 
    "getTypedItemsByCDs", 
    "getVehPostProgression", 
    "getVehicle", 
    "getVehicleCopy", 
    "getVehicleCopyByCD", 
    "getVehicleDossier", 
    "getVehicleDossiersIterator", 
    "getVehicles", 
    "getWTR", 
    "giftSystem", 
    "goodies", 
    "hasAnyTmanInBarracks", 
    "invalidateCache", 
    "inventory", 
    "onDisconnected", 
    "petSystem", 
    "ranked", 
    "recycleBin", 
    "removeUnsuitableTankmen", 
    "requestUserDossier", 
    "requestUserVehicleDossier", 
    "sessionStats", 
    "shop", 
    "stats", 
    "tankmenInBarracksCount", 
    "tankmenStatsCache", 
    "tokens", 
    "unloadUserDossier", 
    "vehicleRotation"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### skeletons.gui.shared.IItemsRequester.achievements20

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.anonymizer

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.badges

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.battlePass

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.battleRoyale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.blueprints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.challenges

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.doesVehicleExist

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.dossiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.epicMetaGame

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.festivity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.freeTankmenBerthsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.gameRestrictions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.getAccountDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.getBadgeByID

- Kind: method
- Signature: (self, badgeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.getBadges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.getBattleRoyaleStats

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.getClanInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.getCrewSkin

- Kind: method
- Signature: (self, skinID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.getDismissedTankmen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.getDogTag

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.getInventoryTankmen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.getInventoryTankmenRO

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.getItem

- Kind: method
- Signature: (self, itemTypeID, nationID, innationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.getItemByCD

- Kind: method
- Signature: (self, typeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.getItemsAsync

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.getLayout

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.getLayoutState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.getLayoutsVehicleCopy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.getPreviousItem

- Kind: method
- Signature: (self, itemTypeID, invDataIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.getReceivedBadges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.getServiceRecordCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.getStockVehicle

- Kind: method
- Signature: (self, typeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.getTankman

- Kind: method
- Signature: (self, tmanInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.getTankmanDossier

- Kind: method
- Signature: (self, tmanInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.getTankmen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemType, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.getVehPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.getVehicle

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.getVehicleCopy

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.getVehicleCopyByCD

- Kind: method
- Signature: (self, typeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.getVehicleDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.getVehicleDossiersIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.getVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.getWTR

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.giftSystem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.goodies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.hasAnyTmanInBarracks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.invalidateCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.inventory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.petSystem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.ranked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.recycleBin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.removeUnsuitableTankmen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.requestUserDossier

- Kind: method
- Signature: (self, databaseID, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.requestUserVehicleDossier

- Kind: method
- Signature: (self, databaseID, vehTypeCompDescr, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.sessionStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.shop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.stats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.tankmenInBarracksCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.tankmenStatsCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.tokens

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.unloadUserDossier

- Kind: method
- Signature: (self, databaseID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

### skeletons.gui.shared.IItemsRequester.vehicleRotation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.shared.IItemsRequester"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- skeletons.gui.shared.Event — DECLARES_METHOD → skeletons.gui.shared.Event.clear (Runtime class dictionary)
- skeletons.gui.shared.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- skeletons.gui.shared.IItemsCache — DECLARES_METHOD → skeletons.gui.shared.IItemsCache.fini (Runtime class dictionary)
- skeletons.gui.shared.IItemsCache — DECLARES_METHOD → skeletons.gui.shared.IItemsCache.init (Runtime class dictionary)
- skeletons.gui.shared.IItemsCache — DECLARES_METHOD → skeletons.gui.shared.IItemsCache.onDisconnected (Runtime class dictionary)
- skeletons.gui.shared.IItemsCache — DECLARES_METHOD → skeletons.gui.shared.IItemsCache.update (Runtime class dictionary)
- skeletons.gui.shared.IItemsCache — DECLARES_PROPERTY → skeletons.gui.shared.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- skeletons.gui.shared.IItemsCache — DECLARES_PROPERTY → skeletons.gui.shared.IItemsCache.items (Runtime property descriptor)
- skeletons.gui.shared.IItemsCache — DECLARES_PROPERTY → skeletons.gui.shared.IItemsCache.waitForSync (Runtime property descriptor)
- skeletons.gui.shared.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- skeletons.gui.shared.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.IItemsRequester.doesVehicleExist (Runtime class dictionary)
- skeletons.gui.shared.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.IItemsRequester.freeTankmenBerthsCount (Runtime class dictionary)
- skeletons.gui.shared.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.IItemsRequester.getAccountDossier (Runtime class dictionary)
- skeletons.gui.shared.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.IItemsRequester.getBadgeByID (Runtime class dictionary)
- skeletons.gui.shared.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.IItemsRequester.getBadges (Runtime class dictionary)
- skeletons.gui.shared.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.IItemsRequester.getBattleRoyaleStats (Runtime class dictionary)
- skeletons.gui.shared.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.IItemsRequester.getClanInfo (Runtime class dictionary)
- skeletons.gui.shared.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.IItemsRequester.getCrewSkin (Runtime class dictionary)
- skeletons.gui.shared.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.IItemsRequester.getDismissedTankmen (Runtime class dictionary)
- skeletons.gui.shared.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.IItemsRequester.getDogTag (Runtime class dictionary)
- skeletons.gui.shared.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.IItemsRequester.getInventoryTankmen (Runtime class dictionary)
- skeletons.gui.shared.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.IItemsRequester.getInventoryTankmenRO (Runtime class dictionary)
- skeletons.gui.shared.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.IItemsRequester.getItem (Runtime class dictionary)
- skeletons.gui.shared.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.IItemsRequester.getItemByCD (Runtime class dictionary)
- skeletons.gui.shared.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.IItemsRequester.getItems (Runtime class dictionary)
- skeletons.gui.shared.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.IItemsRequester.getItemsAsync (Runtime class dictionary)
- skeletons.gui.shared.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.IItemsRequester.getLayout (Runtime class dictionary)
- skeletons.gui.shared.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.IItemsRequester.getLayoutState (Runtime class dictionary)
- skeletons.gui.shared.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.IItemsRequester.getLayoutsVehicleCopy (Runtime class dictionary)
- skeletons.gui.shared.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.IItemsRequester.getPreviousItem (Runtime class dictionary)
- skeletons.gui.shared.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.IItemsRequester.getReceivedBadges (Runtime class dictionary)
- skeletons.gui.shared.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.IItemsRequester.getServiceRecordCustomization (Runtime class dictionary)
- skeletons.gui.shared.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.IItemsRequester.getStockVehicle (Runtime class dictionary)
- skeletons.gui.shared.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.IItemsRequester.getStyles (Runtime class dictionary)
- skeletons.gui.shared.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.IItemsRequester.getTankman (Runtime class dictionary)
- skeletons.gui.shared.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.IItemsRequester.getTankmanDossier (Runtime class dictionary)
- skeletons.gui.shared.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.IItemsRequester.getTankmen (Runtime class dictionary)
- skeletons.gui.shared.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.IItemsRequester.getTypedItemsByCDs (Runtime class dictionary)
- skeletons.gui.shared.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.IItemsRequester.getVehPostProgression (Runtime class dictionary)
- skeletons.gui.shared.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.IItemsRequester.getVehicle (Runtime class dictionary)
- skeletons.gui.shared.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.IItemsRequester.getVehicleCopy (Runtime class dictionary)
- skeletons.gui.shared.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.IItemsRequester.getVehicleCopyByCD (Runtime class dictionary)
- skeletons.gui.shared.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.IItemsRequester.getVehicleDossier (Runtime class dictionary)
- skeletons.gui.shared.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.IItemsRequester.getVehicleDossiersIterator (Runtime class dictionary)
- skeletons.gui.shared.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.IItemsRequester.getVehicles (Runtime class dictionary)
- skeletons.gui.shared.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.IItemsRequester.getWTR (Runtime class dictionary)
- skeletons.gui.shared.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.IItemsRequester.hasAnyTmanInBarracks (Runtime class dictionary)
- skeletons.gui.shared.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.IItemsRequester.invalidateCache (Runtime class dictionary)
- skeletons.gui.shared.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.IItemsRequester.onDisconnected (Runtime class dictionary)
- skeletons.gui.shared.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.IItemsRequester.removeUnsuitableTankmen (Runtime class dictionary)
- skeletons.gui.shared.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.IItemsRequester.requestUserDossier (Runtime class dictionary)
- skeletons.gui.shared.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.IItemsRequester.requestUserVehicleDossier (Runtime class dictionary)
- skeletons.gui.shared.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.IItemsRequester.tankmenInBarracksCount (Runtime class dictionary)
- skeletons.gui.shared.IItemsRequester — DECLARES_METHOD → skeletons.gui.shared.IItemsRequester.unloadUserDossier (Runtime class dictionary)
- skeletons.gui.shared.IItemsRequester — DECLARES_PROPERTY → skeletons.gui.shared.IItemsRequester.achievements20 (Runtime property descriptor)
- skeletons.gui.shared.IItemsRequester — DECLARES_PROPERTY → skeletons.gui.shared.IItemsRequester.anonymizer (Runtime property descriptor)
- skeletons.gui.shared.IItemsRequester — DECLARES_PROPERTY → skeletons.gui.shared.IItemsRequester.badges (Runtime property descriptor)
- skeletons.gui.shared.IItemsRequester — DECLARES_PROPERTY → skeletons.gui.shared.IItemsRequester.battlePass (Runtime property descriptor)
- skeletons.gui.shared.IItemsRequester — DECLARES_PROPERTY → skeletons.gui.shared.IItemsRequester.battleRoyale (Runtime property descriptor)
- skeletons.gui.shared.IItemsRequester — DECLARES_PROPERTY → skeletons.gui.shared.IItemsRequester.blueprints (Runtime property descriptor)
- skeletons.gui.shared.IItemsRequester — DECLARES_PROPERTY → skeletons.gui.shared.IItemsRequester.challenges (Runtime property descriptor)
- skeletons.gui.shared.IItemsRequester — DECLARES_PROPERTY → skeletons.gui.shared.IItemsRequester.dossiers (Runtime property descriptor)
- skeletons.gui.shared.IItemsRequester — DECLARES_PROPERTY → skeletons.gui.shared.IItemsRequester.epicMetaGame (Runtime property descriptor)
- skeletons.gui.shared.IItemsRequester — DECLARES_PROPERTY → skeletons.gui.shared.IItemsRequester.festivity (Runtime property descriptor)
- skeletons.gui.shared.IItemsRequester — DECLARES_PROPERTY → skeletons.gui.shared.IItemsRequester.gameRestrictions (Runtime property descriptor)
- skeletons.gui.shared.IItemsRequester — DECLARES_PROPERTY → skeletons.gui.shared.IItemsRequester.giftSystem (Runtime property descriptor)
- skeletons.gui.shared.IItemsRequester — DECLARES_PROPERTY → skeletons.gui.shared.IItemsRequester.goodies (Runtime property descriptor)
- skeletons.gui.shared.IItemsRequester — DECLARES_PROPERTY → skeletons.gui.shared.IItemsRequester.inventory (Runtime property descriptor)
- skeletons.gui.shared.IItemsRequester — DECLARES_PROPERTY → skeletons.gui.shared.IItemsRequester.petSystem (Runtime property descriptor)
- skeletons.gui.shared.IItemsRequester — DECLARES_PROPERTY → skeletons.gui.shared.IItemsRequester.ranked (Runtime property descriptor)
- skeletons.gui.shared.IItemsRequester — DECLARES_PROPERTY → skeletons.gui.shared.IItemsRequester.recycleBin (Runtime property descriptor)
- skeletons.gui.shared.IItemsRequester — DECLARES_PROPERTY → skeletons.gui.shared.IItemsRequester.sessionStats (Runtime property descriptor)
- skeletons.gui.shared.IItemsRequester — DECLARES_PROPERTY → skeletons.gui.shared.IItemsRequester.shop (Runtime property descriptor)
- skeletons.gui.shared.IItemsRequester — DECLARES_PROPERTY → skeletons.gui.shared.IItemsRequester.stats (Runtime property descriptor)
- skeletons.gui.shared.IItemsRequester — DECLARES_PROPERTY → skeletons.gui.shared.IItemsRequester.tankmenStatsCache (Runtime property descriptor)
- skeletons.gui.shared.IItemsRequester — DECLARES_PROPERTY → skeletons.gui.shared.IItemsRequester.tokens (Runtime property descriptor)
- skeletons.gui.shared.IItemsRequester — DECLARES_PROPERTY → skeletons.gui.shared.IItemsRequester.vehicleRotation (Runtime property descriptor)
- skeletons.gui.shared.IItemsRequester — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- skeletons.gui.shared — IMPORTS → skeletons.gui.shared.gui_items (Runtime module namespace reference)
- skeletons.gui.shared — IMPORTS → skeletons.gui.shared.promo (Runtime module namespace reference)
- skeletons.gui.shared — IMPORTS → skeletons.gui.shared.utils (Runtime module namespace reference)
- skeletons.gui.shared — IMPORTS → skeletons.gui.shared.utils.requesters (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:04Z | runtime_introspection | Read-only REPL inventory: 79 symbols and 82 relationships.
