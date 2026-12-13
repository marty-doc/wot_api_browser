# last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component runtime API

- Module: last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:20Z
- Symbols: 54
- Resources: 0

## Runtime symbols

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "ALL_MODE_VEHICLE_CRITERIA", 
    "CACHE_SYNC_REASON", 
    "Event", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "ILSController", 
    "IVehicleFilter", 
    "LSVehiclesFilterComponent", 
    "REQ_CRITERIA", 
    "_VEHICLE_UPDATES", 
    "absolute_import", 
    "dependency", 
    "typing"
  ]
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ALL_MODE_VEHICLE_CRITERIA

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_protector", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_conditions", 
      "type": "__builtin__.tuple"
    }
  ], 
  "class": "gui.shared.utils.requesters.ItemsRequester.RequestCriteria"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.CACHE_SYNC_REASON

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

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.GUI_ITEM_TYPE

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

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache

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

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController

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

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.getConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.getModeSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.getSuitableVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.getVehiclesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.getVehiclesCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.isBattlesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.isEventPrb

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.isHangar3dPointRewardVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.isHangar3dPointVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.isInfoPageEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.isIntroVideoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.isLootBoxEntryPointEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.isMetaInfoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.isParallaxEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.isPromoScreenEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.lootBoxesEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.openHangar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.selectBattle

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.selectRandomMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IVehicleFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "criteria", 
    "destroy", 
    "initialize", 
    "onDiff", 
    "vehicles"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IVehicleFilter.criteria

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IVehicleFilter"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IVehicleFilter.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IVehicleFilter"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IVehicleFilter.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IVehicleFilter"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IVehicleFilter.vehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IVehicleFilter"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_LSVehiclesFilterComponent__createVehiclesDict", 
    "_LSVehiclesFilterComponent__onCacheResync", 
    "_itemsCache", 
    "_lsCtrl", 
    "criteria", 
    "destroy", 
    "initialize", 
    "vehicles"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter"
  ]
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent._LSVehiclesFilterComponent__createVehiclesDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent._LSVehiclesFilterComponent__onCacheResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent.criteria

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent.vehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA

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

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA"
}

### last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.CACHE_SYNC_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache.fini (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache.init (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache.onDisconnected (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache.update (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache.items (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache.waitForSync (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.ILSController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IVehicleFilter — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IVehicleFilter.destroy (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IVehicleFilter — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IVehicleFilter.initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IVehicleFilter — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IVehicleFilter.criteria (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IVehicleFilter — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IVehicleFilter.vehicles (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.IVehicleFilter — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent._LSVehiclesFilterComponent__createVehiclesDict (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent._LSVehiclesFilterComponent__onCacheResync (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent.destroy (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent.initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent.criteria (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent — DECLARES_PROPERTY → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent.vehicles (Runtime property descriptor)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.LSVehiclesFilterComponent — INHERITS → gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA — DECLARES_METHOD → last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component — EXPOSES_RUNTIME_INSTANCE → gui.shared.utils.requesters.ItemsRequester.RequestCriteria (Instance found in module global namespace)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component — IMPORTS → Event (Runtime module namespace reference)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component — IMPORTS → helpers.dependency (Runtime module namespace reference)
- last_stand.gui.impl.lobby.vehicles_data_providers.ls_vehicles_filter_component — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:20Z | runtime_introspection | Read-only REPL inventory: 54 symbols and 56 relationships.
