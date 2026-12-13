# last_stand.gui.prb_control.entities.vehicles_watcher runtime API

- Module: last_stand.gui.prb_control.entities.vehicles_watcher
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:25Z
- Symbols: 52
- Resources: 0

## Runtime symbols

### last_stand.gui.prb_control.entities.vehicles_watcher

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BaseVehiclesWatcher", 
    "FORBIDDEN_VEHICLE_TAGS", 
    "IItemsCache", 
    "ILSController", 
    "REQ_CRITERIA", 
    "VehiclesWatcher", 
    "absolute_import", 
    "dependency", 
    "typing", 
    "viewvalues"
  ]
}

### last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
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

### last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher._BaseVehiclesWatcher__compareVehStateByPriority

- Kind: method
- Signature: (self, oldState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher"
}

### last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher._BaseVehiclesWatcher__setCustomStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher"
}

### last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher._clearCustomsStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher"
}

### last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher._getUnsuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher"
}

### last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher._getUnsuitableVehiclesBase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher"
}

### last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher._getVehiclesCustomStates

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher"
}

### last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher._update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher"
}

### last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher"
}

### last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher"
}

### last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache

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

### last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache"
}

### last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache"
}

### last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache"
}

### last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache"
}

### last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache"
}

### last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache"
}

### last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache"
}

### last_stand.gui.prb_control.entities.vehicles_watcher.ILSController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.ILSController"
}

### last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.ILSController"
}

### last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.getSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.ILSController"
}

### last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.getVehiclesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.ILSController"
}

### last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.getVehiclesCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.ILSController"
}

### last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.ILSController"
}

### last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.isBattlesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.ILSController"
}

### last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.ILSController"
}

### last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.isEventPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.ILSController"
}

### last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.isHangar3dPointRewardVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.ILSController"
}

### last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.isHangar3dPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.ILSController"
}

### last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.isInfoPageEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.ILSController"
}

### last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.isIntroVideoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.ILSController"
}

### last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.isLootBoxEntryPointEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.ILSController"
}

### last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.isMetaInfoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.ILSController"
}

### last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.isParallaxEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.ILSController"
}

### last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.isPromoScreenEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.ILSController"
}

### last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.lootBoxesEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.ILSController"
}

### last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.openHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.ILSController"
}

### last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.selectBattle

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.ILSController"
}

### last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.ILSController"
}

### last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA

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

### last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA"
}

### last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA"
}

### last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA"
}

### last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA"
}

### last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA"
}

### last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA"
}

### last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA"
}

### last_stand.gui.prb_control.entities.vehicles_watcher.VehiclesWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getUnsuitableVehicles", 
    "itemsCache", 
    "lsCtrl"
  ], 
  "bases": [
    "gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher"
  ]
}

### last_stand.gui.prb_control.entities.vehicles_watcher.VehiclesWatcher._getUnsuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.prb_control.entities.vehicles_watcher.VehiclesWatcher"
}

### last_stand.gui.prb_control.entities.vehicles_watcher.viewvalues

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

- last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher — DECLARES_METHOD → last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher._BaseVehiclesWatcher__compareVehStateByPriority (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher — DECLARES_METHOD → last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher._BaseVehiclesWatcher__setCustomStates (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher — DECLARES_METHOD → last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher._clearCustomsStates (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher — DECLARES_METHOD → last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher — DECLARES_METHOD → last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher._getUnsuitableVehiclesBase (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher — DECLARES_METHOD → last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher._getVehiclesCustomStates (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher — DECLARES_METHOD → last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher._update (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher — DECLARES_METHOD → last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher.start (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher — DECLARES_METHOD → last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher.stop (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.BaseVehiclesWatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache.fini (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache.init (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache.onDisconnected (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache — DECLARES_METHOD → last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache.update (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache.items (Runtime property descriptor)
- last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache.waitForSync (Runtime property descriptor)
- last_stand.gui.prb_control.entities.vehicles_watcher.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- last_stand.gui.prb_control.entities.vehicles_watcher.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.ILSController — DECLARES_METHOD → last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.ILSController — DECLARES_PROPERTY → last_stand.gui.prb_control.entities.vehicles_watcher.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.prb_control.entities.vehicles_watcher.ILSController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA — DECLARES_METHOD → last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA — DECLARES_METHOD → last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA — DECLARES_METHOD → last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA — DECLARES_METHOD → last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA — DECLARES_METHOD → last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA — DECLARES_METHOD → last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA — DECLARES_METHOD → last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.prb_control.entities.vehicles_watcher.VehiclesWatcher — DECLARES_METHOD → last_stand.gui.prb_control.entities.vehicles_watcher.VehiclesWatcher._getUnsuitableVehicles (Runtime class dictionary)
- last_stand.gui.prb_control.entities.vehicles_watcher.VehiclesWatcher — INHERITS → gui.prb_control.entities.base.pre_queue.vehicles_watcher.BaseVehiclesWatcher (Runtime class __bases__)
- last_stand.gui.prb_control.entities.vehicles_watcher — IMPORTS → helpers.dependency (Runtime module namespace reference)
- last_stand.gui.prb_control.entities.vehicles_watcher — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:25Z | runtime_introspection | Read-only REPL inventory: 52 symbols and 52 relationships.
