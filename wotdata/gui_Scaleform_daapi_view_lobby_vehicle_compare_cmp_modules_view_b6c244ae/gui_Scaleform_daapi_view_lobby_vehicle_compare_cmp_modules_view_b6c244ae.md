# gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view runtime API

- Module: gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:15Z
- Symbols: 399
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "AVAILABLE_NAMES", 
    "BigWorld", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "ModulesInstaller", 
    "NODE_STATE_FLAGS", 
    "ResearchItemsData", 
    "VEHICLE_COMPARE_CONSTANTS", 
    "VEH_COMPARE", 
    "Vehicle", 
    "VehicleCompareConfiguratorBaseView", 
    "VehicleModulesView", 
    "VehicleModulesViewMeta", 
    "_MODULES_TYPES", 
    "_PreviewItemsData", 
    "_logger", 
    "_ms", 
    "absolute_import", 
    "adisp_process", 
    "cmp_helpers", 
    "dependency", 
    "dumpers", 
    "getInstalledModulesCDs", 
    "getPreviewInstallerProcessor", 
    "getTypeOfCompactDescr", 
    "iteritems", 
    "logging", 
    "nodes"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ModulesInstaller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_ModuleDependencies__addConflicted", 
    "_ModuleDependencies__conflictedModulesCD", 
    "_ModuleDependencies__getSuitableModulesForGun", 
    "_ModuleDependencies__hasConflicted", 
    "_ModuleDependencies__initConflictedList", 
    "_ModuleDependencies__stockModules", 
    "_getModule", 
    "_installModule", 
    "clearConflictedModules", 
    "dispose", 
    "getConflictedModules", 
    "getSuitableChassis", 
    "hasConflicted", 
    "updateConflicted"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ModulesInstaller._ModuleDependencies__addConflicted

- Kind: method
- Signature: (self, moduleTypeID, moduleCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ModulesInstaller"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ModulesInstaller._ModuleDependencies__getSuitableModulesForGun

- Kind: method
- Signature: (self, gunIntCD, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ModulesInstaller"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ModulesInstaller._ModuleDependencies__initConflictedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ModulesInstaller"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ModulesInstaller._getModule

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ModulesInstaller"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ModulesInstaller._installModule

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ModulesInstaller"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ModulesInstaller.clearConflictedModules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ModulesInstaller"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ModulesInstaller.dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ModulesInstaller"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ModulesInstaller.getConflictedModules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ModulesInstaller"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ModulesInstaller.getSuitableChassis

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ModulesInstaller"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ModulesInstaller.hasConflicted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ModulesInstaller"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ModulesInstaller.updateConflicted

- Kind: method
- Signature: (self, moduleId, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ModulesInstaller"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.NODE_STATE_FLAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "ACTION", 
    "ANNOUNCEMENT", 
    "AUTO_UNLOCKED", 
    "BLUEPRINT", 
    "CAN_SELL", 
    "CAN_TRADE_IN", 
    "CAN_TRADE_OFF", 
    "COLLECTIBLE", 
    "COLLECTIBLE_ACTION", 
    "DASHED", 
    "ELITE", 
    "ENOUGH_MONEY", 
    "ENOUGH_XP", 
    "HAS_TECH_TREE_EVENT", 
    "INSTALLED", 
    "IN_INVENTORY", 
    "LAST_2_BUY", 
    "LOCKED", 
    "NEXT_2_UNLOCK", 
    "NOT_CLICKABLE", 
    "PREMIUM", 
    "PURCHASE_DISABLED", 
    "RENT_AVAILABLE", 
    "RESTORE_AVAILABLE", 
    "SELECTED", 
    "TECH_TREE_EVENT_DISCOUNT_ONLY", 
    "UNLOCKED", 
    "VEHICLE_CAN_BE_CHANGED", 
    "VEHICLE_IN_RENT", 
    "VEHICLE_RENTAL_IS_OVER", 
    "WAS_IN_BATTLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "_ResearchItemsData__fixLevel", 
    "_ResearchItemsData__fixPath", 
    "_addTopNode", 
    "_canSell", 
    "_findNext2UnlockItems", 
    "_getAnnouncementData", 
    "_getNewCost", 
    "_getNodeData", 
    "_getNodesToInvalidate", 
    "_getRootUnlocksDescrs", 
    "_itemsCache", 
    "_loadAnnouncement", 
    "_loadAutoUnlockItems", 
    "_loadItems", 
    "_loadRoot", 
    "_loadTopLevel", 
    "_mayObtainForMoney", 
    "_moduleInstaller", 
    "_needLast2BuyFlag", 
    "_rootCD", 
    "_setModuleInstaller", 
    "clear", 
    "clearRootCD", 
    "getNationID", 
    "getRootCD", 
    "getRootItem", 
    "getRootNode", 
    "getTopLevel", 
    "getTopLevelByItemCD", 
    "getUrgentIds", 
    "invalidateHovered", 
    "invalidateInstalled", 
    "invalidateItem", 
    "invalidateUnlocks", 
    "invalidateVehicleCollectorState", 
    "isInstallItemsEnabled", 
    "isRedrawNodes", 
    "load", 
    "setRootCD"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData._ResearchItemsData__fixLevel

- Kind: method
- Signature: (self, itemTypeID, path, maxPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData._ResearchItemsData__fixPath

- Kind: method
- Signature: (self, itemTypeID, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData._addTopNode

- Kind: method
- Signature: (self, nodeCD, node)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData._canSell

- Kind: method
- Signature: (self, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData._findNext2UnlockItems

- Kind: method
- Signature: (self, nodes_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData._getAnnouncementData

- Kind: method
- Signature: (self, nodeCD, path, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData._getNewCost

- Kind: method
- Signature: (self, vehicleCD, level, oldCost)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData._getNodeData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData._getNodesToInvalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData._getRootUnlocksDescrs

- Kind: method
- Signature: (self, rootItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData._loadAnnouncement

- Kind: method
- Signature: (self, rootItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData._loadAutoUnlockItems

- Kind: method
- Signature: (self, rootItem, unlockStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData._loadItems

- Kind: method
- Signature: (self, rootItem, unlockStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData._loadRoot

- Kind: method
- Signature: (self, rootItem, unlockStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData._loadTopLevel

- Kind: method
- Signature: (self, rootItem, unlockStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData._mayObtainForMoney

- Kind: method
- Signature: (self, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData._needLast2BuyFlag

- Kind: method
- Signature: (self, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData._setModuleInstaller

- Kind: method
- Signature: (cls, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData.clearRootCD

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData.getNationID

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData.getRootCD

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData.getRootItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData.getRootNode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData.getTopLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData.getTopLevelByItemCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData.getUrgentIds

- Kind: method
- Signature: (self, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData.invalidateHovered

- Kind: method
- Signature: (self, nodeCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData.invalidateInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData.invalidateItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData.invalidateUnlocks

- Kind: method
- Signature: (self, unlocks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData.invalidateVehicleCollectorState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData.isInstallItemsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData.isRedrawNodes

- Kind: method
- Signature: (self, unlocks)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData.load

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData.setRootCD

- Kind: method
- Signature: (cls, cd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VEHICLE_COMPARE_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "VEHICLE_CMP_ADD_VEHICLE_POPOVER", 
    "VEHICLE_COMPARE_CART_POPOVER", 
    "VEHICLE_COMPARE_PARAMS", 
    "VEHICLE_CONFIGURATOR_EQUIPMENT_WIDGET", 
    "VEHICLE_CONFIGURATOR_MODIFICATIONS_WIDGET", 
    "VEHICLE_CONFIGURATOR_PARAM_RENDERER_LINKAGE", 
    "VEHICLE_CONFIGURATOR_SKILLS_WIDGET", 
    "VEHICLE_CONFIGURATOR_VIEW", 
    "VEHICLE_CONFIGURATOR_VIEW_LINKAGE", 
    "VEHICLE_MODULES_VIEW", 
    "VEHICLE_MODULES_VIEW_LINKAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VEH_COMPARE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 192, 
  "attribute_names": [
    "ADDVEHPOPOVER_BTNADD", 
    "ADDVEHPOPOVER_BTNCANCEL", 
    "ADDVEHPOPOVER_HEADER", 
    "ADDVEHPOPOVER_SHOWONLYMYVAHICLES", 
    "ADDVEHPOPOVER_TOOLTIPS_ADDTOCOMPARE", 
    "ADDVEHPOPOVER_TOOLTIPS_ADDTOCOMPAREDISABLED", 
    "ADDVEHPOPOVER_TOOLTIPS_ADDTOCOMPAREDISABLED_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_ADDTOCOMPAREDISABLED_HEADER", 
    "ADDVEHPOPOVER_TOOLTIPS_ADDTOCOMPARE_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_ADDTOCOMPARE_HEADER", 
    "ADDVEHPOPOVER_TOOLTIPS_INHANGAR", 
    "ADDVEHPOPOVER_TOOLTIPS_INHANGAR_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_INHANGAR_HEADER", 
    "ADDVEHPOPOVER_TOOLTIPS_LEVEL", 
    "ADDVEHPOPOVER_TOOLTIPS_LEVEL_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_LEVEL_HEADER", 
    "ADDVEHPOPOVER_TOOLTIPS_NATION", 
    "ADDVEHPOPOVER_TOOLTIPS_NATION_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_NATION_HEADER", 
    "ADDVEHPOPOVER_TOOLTIPS_SELECTVEHICLE", 
    "ADDVEHPOPOVER_TOOLTIPS_SELECTVEHICLE_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_SELECTVEHICLE_HEADER", 
    "ADDVEHPOPOVER_TOOLTIPS_TITLE", 
    "ADDVEHPOPOVER_TOOLTIPS_TITLE_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_TITLE_HEADER", 
    "ADDVEHPOPOVER_TOOLTIPS_TYPE", 
    "ADDVEHPOPOVER_TOOLTIPS_TYPE_BODY", 
    "ADDVEHPOPOVER_TOOLTIPS_TYPE_HEADER", 
    "ADDVEHPOPOVER_VEHICLENAME", 
    "CARTPOPOVER_CONFIGURATIONTYPE_BASIC", 
    "CARTPOPOVER_CONFIGURATIONTYPE_CURRENT", 
    "CARTPOPOVER_CONFIGURATIONTYPE_CUSTOM", 
    "CARTPOPOVER_CONFIGURATIONTYPE_ENUM", 
    "CARTPOPOVER_CONFIGURATIONTYPE_PREMIUM", 
    "CARTPOPOVER_FULLBASKETCMPBTN_TOOLTIP", 
    "CARTPOPOVER_FULLBASKETCMPBTN_TOOLTIP_ATTENTION", 
    "CARTPOPOVER_FULLBASKETCMPBTN_TOOLTIP_HEADER", 
    "CARTPOPOVER_GOTOCOMPAREBTN_LABEL", 
    "CARTPOPOVER_OPENCMPBTN_TOOLTIP", 
    "CARTPOPOVER_OPENCMPBTN_TOOLTIP_BODY", 
    "CARTPOPOVER_OPENCMPBTN_TOOLTIP_HEADER", 
    "CARTPOPOVER_REMOVEALLBTN_LABEL", 
    "CARTPOPOVER_REMOVEALLBTN_TOOLTIP", 
    "CARTPOPOVER_REMOVEALLBTN_TOOLTIP_BODY", 
    "CARTPOPOVER_REMOVEALLBTN_TOOLTIP_HEADER", 
    "CARTPOPOVER_REMOVEBTNLOCKED_TOOLTIP", 
    "CARTPOPOVER_REMOVEBTNLOCKED_TOOLTIP_BODY", 
    "CARTPOPOVER_REMOVEBTNLOCKED_TOOLTIP_HEADER", 
    "CARTPOPOVER_REMOVEBTN_TOOLTIP", 
    "CARTPOPOVER_REMOVEBTN_TOOLTIP_BODY", 
    "CARTPOPOVER_REMOVEBTN_TOOLTIP_HEADER", 
    "CARTPOPOVER_REMOVELOCKEDBTN_TOOLTIP", 
    "CARTPOPOVER_REMOVELOCKEDBTN_TOOLTIP_BODY", 
    "CARTPOPOVER_REMOVELOCKEDBTN_TOOLTIP_HEADER", 
    "CARTPOPOVER_SORTING_NATION", 
    "CARTPOPOVER_SORTING_NATION_BODY", 
    "CARTPOPOVER_SORTING_NATION_HEADER", 
    "CARTPOPOVER_SORTING_VEHLVL", 
    "CARTPOPOVER_SORTING_VEHLVL_BODY", 
    "CARTPOPOVER_SORTING_VEHLVL_HEADER", 
    "CARTPOPOVER_SORTING_VEHNAME", 
    "CARTPOPOVER_SORTING_VEHNAME_TOOLTIP", 
    "CARTPOPOVER_SORTING_VEHNAME_TOOLTIP_BODY", 
    "CARTPOPOVER_SORTING_VEHNAME_TOOLTIP_HEADER", 
    "CARTPOPOVER_SORTING_VEHTYPE", 
    "CARTPOPOVER_SORTING_VEHTYPE_BODY", 
    "CARTPOPOVER_SORTING_VEHTYPE_HEADER", 
    "CARTPOPOVER_TITLE", 
    "COMPAREVEHICLEBTN_TOOLTIPS_DISABLEDONSERVER_ATTENTION", 
    "HEADER_CLOSEBTN_LABEL", 
    "MENU_CLONEFORCOMPARE", 
    "MODULESVIEW_CLOSEBTNLABEL", 
    "MODULESVIEW_CLOSEBTNLABEL_TOOLTIP", 
    "MODULESVIEW_CLOSEBTNLABEL_TOOLTIP_BODY", 
    "MODULESVIEW_CLOSEBTNLABEL_TOOLTIP_HEADER", 
    "MODULESVIEW_COMPAREBTNLABEL", 
    "MODULESVIEW_COMPAREBTNLABEL_TOOLTIP", 
    "MODULESVIEW_COMPAREBTNLABEL_TOOLTIP_BODY", 
    "MODULESVIEW_COMPAREBTNLABEL_TOOLTIP_HEADER", 
    "MODULESVIEW_RESETBTNLABEL", 
    "MODULESVIEW_RESETBTNLABEL_TOOLTIP", 
    "MODULESVIEW_RESETBTNLABEL_TOOLTIP_BODY", 
    "MODULESVIEW_RESETBTNLABEL_TOOLTIP_HEADER", 
    "MODULESVIEW_TITLE", 
    "MODULESVIEW_VEHICLESTATUS_INHANGAR", 
    "MODULESVIEW_VEHICLESTATUS_READYTOBUY", 
    "MODULESVIEW_VEHICLESTATUS_READYTORESEARCH", 
    "SKILLSCONF_EMPTY", 
    "SKILLSCONF_EMPTYTOOLTIP_BODY", 
    "SKILLSCONF_EMPTYTOOLTIP_HEADER", 
    "SKILLSCONF_HEADER", 
    "SKILLSELECT_BONUSSKILLS", 
    "SKILLSELECT_BUTTON_ADDTOCOMPARE", 
    "SKILLSELECT_BUTTON_CANCEL", 
    "SKILLSELECT_BUTTON_RESTORE", 
    "SKILLSELECT_MAJORSKILLS", 
    "SKILLSELECT_TOOLTIPHINT", 
    "SKILLSELECT_TOOLTIP_ADDITIONALROLES", 
    "SKILLSELECT_TOOLTIP_GENERALPRINCIPLE", 
    "SKILLSELECT_TOOLTIP_GENERALPRINCIPLEDESCRIPTION", 
    "SKILLSELECT_TOOLTIP_HEADING", 
    "SKILLSELECT_TOOLTIP_ROLES", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_ADDTOCOMPARE", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_ADDTOCOMPARE_BODY", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_ADDTOCOMPARE_HEADER", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_CANNOTADDTOCOMPARE_BODY", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_CANNOTADDTOCOMPARE_HEADER", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_DISABLED", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_DISABLED_BODY", 
    "STORE_COMPAREVEHICLEBTN_TOOLTIPS_DISABLED_HEADER", 
    "TECHTREE_TOOLTIPS_ADDTOCOMPARE", 
    "TECHTREE_TOOLTIPS_ADDTOCOMPARE_BODY", 
    "TECHTREE_TOOLTIPS_ADDTOCOMPARE_HEADER", 
    "VEHCONF_APPLYBTNLABEL", 
    "VEHCONF_BTNCLEANUP", 
    "VEHCONF_CANCELBTNLABEL", 
    "VEHCONF_CANCELBTNLABEL_TOOLTIP", 
    "VEHCONF_CANCELBTNLABEL_TOOLTIP_BODY", 
    "VEHCONF_CANCELBTNLABEL_TOOLTIP_HEADER", 
    "VEHCONF_COMPAREBTNLABEL_TOOLTIP", 
    "VEHCONF_COMPAREBTNLABEL_TOOLTIP_BODY", 
    "VEHCONF_COMPAREBTNLABEL_TOOLTIP_HEADER", 
    "VEHCONF_CONFAVAILABLE", 
    "VEHCONF_DOESNTAFFECT", 
    "VEHCONF_EQUIPMENT", 
    "VEHCONF_HEADER", 
    "VEHCONF_MODIFICATIONS_CHOOSE", 
    "VEHCONF_MODIFICATIONS_TITLE", 
    "VEHCONF_MODULES", 
    "VEHCONF_RESETBTNLABEL", 
    "VEHCONF_RESETBTNLABEL_TOOLTIP", 
    "VEHCONF_RESETBTNLABEL_TOOLTIP_BODY", 
    "VEHCONF_RESETBTNLABEL_TOOLTIP_HEADER", 
    "VEHCONF_TOOLTIPS_BTNCLEANUP", 
    "VEHCONF_TOOLTIPS_BTNCLEANUP_BODY", 
    "VEHCONF_TOOLTIPS_BTNCLEANUP_HEADER", 
    "VEHCONF_TOOLTIPS_CAMOINFO", 
    "VEHCONF_TOOLTIPS_CAMOINFODISABLED_BODY", 
    "VEHCONF_TOOLTIPS_CAMOINFODISABLED_HEADER", 
    "VEHCONF_TOOLTIPS_CAMOTITLE", 
    "VEHCONF_TOOLTIPS_DEFCAMOINFO", 
    "VEHCONF_TOOLTIPS_DEVICENOTAFFECTEDTTC", 
    "VEHCONF_TOOLTIPS_MODIFICATIONS_DESCRIPTION", 
    "VEHCONF_TOOLTIPS_MODIFICATIONS_REMOVE", 
    "VEHCONF_TOOLTIPS_MODIFICATIONS_TITLE", 
    "VEHCONF_TOOLTIPS_REVERTBTN_BODY", 
    "VEHCONF_TOOLTIPS_REVERTBTN_HEADER", 
    "VEHCONF_TOOLTIPS_TOPMODULESLABEL_BODY", 
    "VEHCONF_TOOLTIPS_TOPMODULESLABEL_HEADER", 
    "VEHCONF_TOOLTIPS_TOPMODULESOFF_BODY", 
    "VEHCONF_TOOLTIPS_TOPMODULESOFF_HEADER", 
    "VEHCONF_TOOLTIPS_TOPMODULESON_BODY", 
    "VEHCONF_TOOLTIPS_TOPMODULESON_HEADER", 
    "VEHCONF_TOPMODULESBTNLABEL", 
    "VEHCONF_TOPMODULESLABEL", 
    "VEHICLECOMPAREVIEW_BTNADDVEHICLES", 
    "VEHICLECOMPAREVIEW_CONFIGURATIONTYPE_BASIC", 
    "VEHICLECOMPAREVIEW_CONFIGURATIONTYPE_CURRENT", 
    "VEHICLECOMPAREVIEW_CONFIGURATIONTYPE_CUSTOM", 
    "VEHICLECOMPAREVIEW_CONFIGURE", 
    "VEHICLECOMPAREVIEW_TOHANGAR", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_ADDVEHICLES_BODY", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_ADDVEHICLES_HEADER", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_CONFIGURE_BODY", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_CONFIGURE_HEADER", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_REMOVEALLVEHICLES_BODY", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_REMOVEALLVEHICLES_HEADER", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_REMOVEFROMCOMPARE_BODY", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_REMOVEFROMCOMPARE_HEADER", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_TOHANGAR_BODY", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_TOHANGAR_HEADER", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_TOPREVIEW_BODY", 
    "VEHICLECOMPAREVIEW_TOOLTIPS_TOPREVIEW_HEADER", 
    "VEHICLECOMPAREVIEW_TOPPANEL_NOVEHICLE", 
    "VEHICLECOMPAREVIEW_TOPPANEL_PREMIUM", 
    "VEHICLECOMPAREVIEW_TOPPANEL_VEHICLESCOUNT", 
    "VEHICLECOMPAREVIEW_TOPREVIEW", 
    "VEHPREVIEW_COMPAREINFO_ADDTOCOMPARE", 
    "VEHPREVIEW_COMPAREVEHICLEBTN_TOOLTIPS_ADDTOCOMPARE", 
    "VEHPREVIEW_COMPAREVEHICLEBTN_TOOLTIPS_ADDTOCOMPARE_BODY", 
    "VEHPREVIEW_COMPAREVEHICLEBTN_TOOLTIPS_ADDTOCOMPARE_HEADER", 
    "VEHPREVIEW_COMPAREVEHICLEBTN_TOOLTIPS_CANNOTADDTOCOMPARE", 
    "VEH

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VEH_COMPARE.cartpopover_configurationtype

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VEH_COMPARE"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 350, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle._Vehicle__calcMinMaxRentDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle._Vehicle__calcSellPrice

- Kind: method
- Signature: (self, proxy, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle._Vehicle__createModules

- Kind: method
- Signature: (self, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle._Vehicle__getCrewSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle._Vehicle__getCustomOutfitComponent

- Kind: method
- Signature: (self, proxy, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle._Vehicle__getEmptyOutfitComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle._Vehicle__getOutfit

- Kind: method
- Signature: (self, component, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle._Vehicle__getRentableState

- Kind: method
- Signature: (self, state, isCurrentPlayer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle._Vehicle__getStateLevel

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle._Vehicle__hasModulesToSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle._Vehicle__initAnchors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle._Vehicle__prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle._buildCrew

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle._calcDefaultSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle._calcSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle._mayPurchase

- Kind: method
- Signature: (self, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle._parseCompDescr

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle._parserOptDevs

- Kind: method
- Signature: (cls, layoutList, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.activeInNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.ammoMaxSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.ammoMinSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.battleAbilities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.battleBoosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.calcCrewBonuses

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.canNotBeSold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.canSell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.canTradeIn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.canTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.checkUndamagedState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.clanLock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.clearCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.clearPostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.compactDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.consumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.copyCrew

- Kind: method
- Signature: (self, otherVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.createAppliedOutfits

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.crew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.crewIndices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.currentSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.discountPercentage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.engine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.fuelTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getAllNationGroupVehs

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getAnchorBySlotId

- Kind: method
- Signature: (self, slotType, areaId, regionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getAnchors

- Kind: method
- Signature: (self, slotType, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getAnyOutfitSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getAutoUnlockedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getAutoUnlockedItemsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getBuiltInEquipmentIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getC11nItemNoveltyCounter

- Kind: method
- Signature: (self, proxy, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getC11nItemsNoveltyCounter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getCrewBySkillLevels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getCrewWithSkills

- Kind: method
- Signature: (self, skillNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getCrewWithoutAllSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getCrewWithoutSelectedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getCrystalsEarnedInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getDisclaimerTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getDisclaimerUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getEliteStatusProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getExtraIconInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getNewC11nItems

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getOutfitComponent

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getPerfectCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getPersonalDiscountPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getRentPackage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getRentPackageActionPrc

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getRentPackagesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getSimilarCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getTankmanBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getTankmanIDBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getUnlockDescrByIntCD

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getUnlocksDescr

- Kind: method
- Signature: (self, unlockIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getUnlocksDescrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getVehicleMechanicItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.groupIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.hasBattleTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.hasBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.hasConsumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.hasCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.hasDisclaimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.hasLimitedRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.hasLockMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.hasModulesToSelect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.hasNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.hasOptionalDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.hasOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.hasOutfitWithItems

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.hasRentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.hasRestoreCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.hasShells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.hasStyle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.hasTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.health

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.iconContour

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.iconSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.iconUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.iconUniqueLight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.ignoreRoleIncompatibility

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.initCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.installPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.installPostProgressionItem

- Kind: method
- Signature: (self, postProgressionItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isAmmoCanSwitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isAmmoEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isAmmoFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isAmmoFullInSetups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isAmmoNotFullInSetups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isAutoBattleBoosterEquip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isAutoEquip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isAutoEquipFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isAutoLoad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isAutoLoadFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isAutoRentStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isAutoRepair

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isAutoReturn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isAwaitingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isBroken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isCollectible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isCrewFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isCrewFullyTrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isCrewHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isCrewLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isCustomStateSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isDisabledForBuy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isDisabledInPremIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isDisabledInRoaming

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isEarnCrystals

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isEpicActionVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isEquipmentLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isExcludedFromSandbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isExternalRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isFavorite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isForbiddenToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isFreeExchange

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isFreeXpReserve

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isFullyElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isGroupReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isInPrebattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isInUnit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isInfiniteRotationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isModeHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isNationChangeAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isObserver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isOnlyForBattleRoyaleBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isOnlyForClanWarsBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isOnlyForComp7Battles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isOnlyForEpicBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isOnlyForEventBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isOnlyForMapsTrainingBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isOptionalDevicesLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isOutfitLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isPostProgressionActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isPostProgressionExists

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isPremiumIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isPreviewAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isProgressionDecalsOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isPurchased

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isReadyToFight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isReadyToPrebattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isReadyToTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isRecentlyRestored

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isRentAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isRentPromotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isRestoreAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isRestorePossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isRoleSlotActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isRoleSlotExists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isRotationApplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isRotationGroupLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isSecret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isSelected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isSetupSwitchActive

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isStorageHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isTelecom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isTelecomDealOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isTelecomRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isTradeInAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isTradeOffAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isUnrecoverable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isUnsuitableToQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isWotPlus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isXPToTman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.lastCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.lock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.maxRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.mayRent

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.mayRestore

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.mayRestoreWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.minRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.minRentPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.miscAttrs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.modelState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.modules

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.optDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.outfits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.postProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.postProgressionAvailability

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.radio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.removeOutfitForSeason

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.rentCompensation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.rentExpiryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.rentExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.rentLeftBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.rentLeftTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.rentLeftWins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.rentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.rentalIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.rentalIsOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.repairCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.restorePrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.roleActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.roleActionsLabels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.roleLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.rotationBattlesLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.rotationGroupIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.rotationGroupNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.searchableShortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.searchableUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.setCustomOutfit

- Kind: method
- Signature: (self, season, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.setCustomState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.setOutfits

- Kind: method
- Signature: (self, fromVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.setupLayouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.shells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.shortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.tradeInBuyPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.tradeOffPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.tradeOffPriceFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.typeBigIconResource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.typeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.typeOfLockingArena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.typeUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.unlockedBy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_VehicleCompareConfiguratorBaseView__tryToInit", 
    "_dispose", 
    "_init", 
    "_populate", 
    "onBasketParametersChanged", 
    "onBattleBoosterUpdated", 
    "onCamouflageUpdated", 
    "onCrewLevelUpdated", 
    "onCrewSkillUpdated", 
    "onEquipmentUpdated", 
    "onModulesUpdated", 
    "onOptDeviceUpdated", 
    "onPostProgressionUpdated", 
    "onResetToDefault", 
    "onShellsUpdated", 
    "onShow", 
    "setContainer"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.VehicleCompareConfiguratorBaseViewMeta.VehicleCompareConfiguratorBaseViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView._VehicleCompareConfiguratorBaseView__tryToInit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView._init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView.onBasketParametersChanged

- Kind: method
- Signature: (self, basketVehData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView.onBattleBoosterUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView.onCamouflageUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView.onCrewLevelUpdated

- Kind: method
- Signature: (self, newLvl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView.onCrewSkillUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView.onEquipmentUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView.onModulesUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView.onOptDeviceUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView.onPostProgressionUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView.onResetToDefault

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView.onShellsUpdated

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView.onShow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView.setContainer

- Kind: method
- Signature: (self, container)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_VehicleModulesView__createVehicleData", 
    "_VehicleModulesView__detectModulesType", 
    "_VehicleModulesView__initialize", 
    "_VehicleModulesView__resetData", 
    "_VehicleModulesView__updateChangedSlots", 
    "_VehicleModulesView__updateModulesData", 
    "_VehicleModulesView__updateModulesType", 
    "_dispose", 
    "_getModule", 
    "_init", 
    "_installModule", 
    "applyConfig", 
    "onCloseView", 
    "onModuleClick", 
    "onModuleHover", 
    "onShow", 
    "resetConfig"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.VehicleModulesViewMeta.VehicleModulesViewMeta", 
    "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_base.VehicleCompareConfiguratorBaseView"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView._VehicleModulesView__createVehicleData

- Kind: method
- Signature: (self, strCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView._VehicleModulesView__detectModulesType

- Kind: method
- Signature: (self, targetVeh)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView._VehicleModulesView__initialize

- Kind: method
- Signature: (self, strCD, modulesType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView._VehicleModulesView__resetData

- Kind: method
- Signature: (self, strCD, modulesType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView._VehicleModulesView__updateChangedSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView._VehicleModulesView__updateModulesData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView._VehicleModulesView__updateModulesType

- Kind: method
- Signature: (self, modulesType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView._getModule

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView._init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView._installModule

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView.applyConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView.onCloseView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView.onModuleClick

- Kind: method
- Signature: (self, moduleId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView.onModuleHover

- Kind: method
- Signature: (self, moduleId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView.onShow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView.resetConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "as_setItemS", 
    "as_setNodesStatesS", 
    "onModuleClick", 
    "onModuleHover"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_base.VehicleCompareConfiguratorBaseView"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesViewMeta.as_setItemS

- Kind: method
- Signature: (self, nation, raw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesViewMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesViewMeta.as_setNodesStatesS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesViewMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesViewMeta.onModuleClick

- Kind: method
- Signature: (self, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesViewMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesViewMeta.onModuleHover

- Kind: method
- Signature: (self, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesViewMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view._MODULES_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BASIC", 
    "CURRENT", 
    "CUSTOM"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view._PreviewItemsData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_getNodeData", 
    "_getRootUnlocksDescrs", 
    "_loadTopLevel", 
    "clear", 
    "getRootItem", 
    "setVehicle"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view._PreviewItemsData._getNodeData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view._PreviewItemsData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view._PreviewItemsData._getRootUnlocksDescrs

- Kind: method
- Signature: (self, rootItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view._PreviewItemsData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view._PreviewItemsData._loadTopLevel

- Kind: method
- Signature: (self, rootItem, unlockStats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view._PreviewItemsData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view._PreviewItemsData.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view._PreviewItemsData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view._PreviewItemsData.getRootItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view._PreviewItemsData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view._PreviewItemsData.setVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view._PreviewItemsData"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view._ms

- Kind: function
- Signature: (key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.getInstalledModulesCDs

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.getPreviewInstallerProcessor

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.getTypeOfCompactDescr

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.iteritems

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

- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ModulesInstaller — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ModulesInstaller._ModuleDependencies__addConflicted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ModulesInstaller — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ModulesInstaller._ModuleDependencies__getSuitableModulesForGun (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ModulesInstaller — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ModulesInstaller._ModuleDependencies__initConflictedList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ModulesInstaller — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ModulesInstaller._getModule (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ModulesInstaller — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ModulesInstaller._installModule (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ModulesInstaller — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ModulesInstaller.clearConflictedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ModulesInstaller — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ModulesInstaller.dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ModulesInstaller — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ModulesInstaller.getConflictedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ModulesInstaller — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ModulesInstaller.getSuitableChassis (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ModulesInstaller — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ModulesInstaller.hasConflicted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ModulesInstaller — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ModulesInstaller.updateConflicted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ModulesInstaller — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.NODE_STATE_FLAGS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData._ResearchItemsData__fixLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData._ResearchItemsData__fixPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData._addTopNode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData._canSell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData._findNext2UnlockItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData._getAnnouncementData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData._getNewCost (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData._getNodeData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData._getNodesToInvalidate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData._getRootUnlocksDescrs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData._loadAnnouncement (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData._loadAutoUnlockItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData._loadItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData._loadRoot (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData._loadTopLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData._mayObtainForMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData._needLast2BuyFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData._setModuleInstaller (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData.clearRootCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData.getNationID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData.getRootCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData.getRootItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData.getRootNode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData.getTopLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData.getTopLevelByItemCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData.getUrgentIds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData.invalidateHovered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData.invalidateInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData.invalidateItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData.invalidateUnlocks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData.invalidateVehicleCollectorState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData.isInstallItemsEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData.isRedrawNodes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData.load (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData.setRootCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.ResearchItemsData — INHERITS → gui.Scaleform.daapi.view.lobby.techtree.data._ItemsData (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VEHICLE_COMPARE_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VEH_COMPARE — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VEH_COMPARE.cartpopover_configurationtype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VEH_COMPARE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView._VehicleCompareConfiguratorBaseView__tryToInit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView._init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView.onBasketParametersChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView.onBattleBoosterUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView.onCamouflageUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView.onCrewLevelUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView.onCrewSkillUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView.onEquipmentUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView.onModulesUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView.onOptDeviceUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView.onPostProgressionUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView.onResetToDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView.onShellsUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView.onShow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView.setContainer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleCompareConfiguratorBaseView — INHERITS → gui.Scaleform.daapi.view.meta.VehicleCompareConfiguratorBaseViewMeta.VehicleCompareConfiguratorBaseViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesViewMeta.as_setItemS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesViewMeta.as_setNodesStatesS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesViewMeta.onModuleClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesViewMeta.onModuleHover (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesViewMeta — INHERITS → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_base.VehicleCompareConfiguratorBaseView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView._VehicleModulesView__createVehicleData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView._VehicleModulesView__detectModulesType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView._VehicleModulesView__initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView._VehicleModulesView__resetData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView._VehicleModulesView__updateChangedSlots (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView._VehicleModulesView__updateModulesData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView._VehicleModulesView__updateModulesType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView._getModule (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView._init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView._installModule (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView.applyConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView.onCloseView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView.onModuleClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView.onModuleHover (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView.onShow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView.resetConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView — INHERITS → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_configurator_base.VehicleCompareConfiguratorBaseView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.VehicleModulesView — INHERITS → gui.Scaleform.daapi.view.meta.VehicleModulesViewMeta.VehicleModulesViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle._buildCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle._compare (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle._getDescriptor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle._getShortInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle._mayPurchase (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle._sortByType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.clearCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.copyCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getAnchors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getMechanics (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getRentPackage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getShopIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.hasLockMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.hasOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.hasStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.initCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.installPostProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isGroupReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.mayPurchase (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.mayRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.mayRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.setCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.setOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.battleAbilities (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.battleBoosters (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.bonuses (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.buyPrices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.canSell (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.canTradeIn (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.canTradeOff (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.chassis (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.clanLock (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.compactDescr (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.consumables (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.crew (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.crewIndices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.discountPercentage (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.engine (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.fuelTank (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.fullDescription (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.groupIDs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.gun (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.hasConsumables (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.hasCrew (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.hasShells (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.hasTurrets (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.health (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.icon (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.iconContour (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.iconSmall (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.iconUnique (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.invID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isAlive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isBroken (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isCollectible (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isCrewFull (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isDisabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isElite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isEvent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isExternalRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isFavorite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isFullyElite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isInBattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isInUnit (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isModeHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isObserver (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isPremium (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isPurchased (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isRentable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isRented (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isScout (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isSecret (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isSelected (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isTelecom (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isUnique (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isWotPlus (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.isXPToTman (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.lastCrew (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.level (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.lock (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.longUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.minRentDuration (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.minRentPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.miscAttrs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.modelState (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.modules (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.name (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.optDevices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.outfits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.postProgression (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.radio (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.rentCompensation (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.rentPackages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.repairCost (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.restorePrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.role (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.roleActions (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.roleLabel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.searchableUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.settings (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.setupLayouts (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.shells (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.shortUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.tags (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.turret (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.type (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.typeDescr (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.typeUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.unlockedBy (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.userName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle.xp (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view.Vehicle — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view._MODULES_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view._PreviewItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view._PreviewItemsData._getNodeData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view._PreviewItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view._PreviewItemsData._getRootUnlocksDescrs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view._PreviewItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view._PreviewItemsData._loadTopLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view._PreviewItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view._PreviewItemsData.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view._PreviewItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view._PreviewItemsData.getRootItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view._PreviewItemsData — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view._PreviewItemsData.setVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view._PreviewItemsData — INHERITS → gui.Scaleform.daapi.view.lobby.techtree.data.ResearchItemsData (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view — IMPORTS → gui.Scaleform.daapi.view.lobby.techtree.dumpers (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view — IMPORTS → gui.Scaleform.daapi.view.lobby.techtree.nodes (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view — IMPORTS → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_helpers (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_modules_view — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:15Z | runtime_introspection | Read-only REPL inventory: 399 symbols and 399 relationships.
