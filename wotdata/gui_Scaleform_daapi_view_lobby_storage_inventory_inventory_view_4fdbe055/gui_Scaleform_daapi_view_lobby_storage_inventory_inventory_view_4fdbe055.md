# gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view runtime API

- Module: gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:55Z
- Symbols: 98
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "GUI_ITEM_TYPE", 
    "GUI_NATIONS_ORDER_INDICES", 
    "ILobbyContext", 
    "IN_GROUP_SORT_KEYS", 
    "IStorageNovelty", 
    "InventoryCategoryStorageView", 
    "InventoryCategoryView", 
    "R", 
    "REQ_CRITERIA", 
    "RegularInventoryCategoryTabView", 
    "STORAGE_CONSTANTS", 
    "StorageCategoryStorageViewMeta", 
    "SwitchState", 
    "TABS_SORT_ORDER", 
    "VERSION", 
    "_OPT_DEVICE_TYPE_ORDER", 
    "_TABS_DATA", 
    "_TABS_ITEM_TYPES", 
    "_crewBookSortKey", 
    "_defaultInGroupSortKey", 
    "_getDeviceCategoriesOrder", 
    "_getTabDataIndexById", 
    "_gunsSortKey", 
    "_optionalDevicesSortKey", 
    "_shellsSortKey", 
    "absolute_import", 
    "backport", 
    "copy", 
    "crewBookOrderKey", 
    "dependency", 
    "showSellDialog", 
    "storage_helpers"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.IStorageNovelty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "skeletons.gui.INovelty"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_InventoryCategoryStorageView__storageNovelty", 
    "_destroy", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "_updateTabCounters", 
    "getTabsData", 
    "onOpenTab", 
    "setActiveState", 
    "setActiveTab"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.StorageCategoryStorageViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView._destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView._updateTabCounters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView.getTabsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView.onOpenTab

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView.setActiveState

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView.setActiveTab

- Kind: method
- Signature: (self, tabId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_buildItems", 
    "_dispose", 
    "_getInvVehicleCriteria", 
    "_getItemList", 
    "_getItemSortKey", 
    "_getItemTypeID", 
    "_getItemTypeIDs", 
    "_getRequestCriteria", 
    "_getVO", 
    "_getVoList", 
    "_inventoryUpdatesCallback", 
    "_populate", 
    "_update", 
    "containItemType", 
    "scrolledToBottom"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._buildItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._getInvVehicleCriteria

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._getItemList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._getItemSortKey

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._getItemTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._getItemTypeIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._getRequestCriteria

- Kind: method
- Signature: (self, invVehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._getVO

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._getVoList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._inventoryUpdatesCallback

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._update

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView.containItemType

- Kind: method
- Signature: (self, itemType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView.scrolledToBottom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA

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

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_RegularInventoryCategoryTabView__lobbyContext", 
    "_RegularInventoryCategoryTabView__onCacheResync", 
    "_dispose", 
    "_getItemList", 
    "_getItemSortKey", 
    "_getItemTypeID", 
    "_getRequestCriteria", 
    "_getVO", 
    "_populate", 
    "_sellItems", 
    "setTabId"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView._RegularInventoryCategoryTabView__onCacheResync

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView._getItemList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView._getItemSortKey

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView._getItemTypeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView._getRequestCriteria

- Kind: method
- Signature: (self, invVehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView._getVO

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView._sellItems

- Kind: method
- Signature: (self, itemId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView.setTabId

- Kind: method
- Signature: (self, tabId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.STORAGE_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "BLUEPRINTS", 
    "BLUEPRINTS_VIEW", 
    "CUSTOMIZATION", 
    "CUSTOMIZATION_VIEW", 
    "FOR_SELL", 
    "FOR_SELL_VIEW", 
    "INVENTORY_TAB_ALL", 
    "INVENTORY_TAB_CONSUMABLE", 
    "INVENTORY_TAB_CREW_BOOKS", 
    "INVENTORY_TAB_EQUIPMENT", 
    "INVENTORY_TAB_MODULES", 
    "INVENTORY_TAB_SHELLS", 
    "IN_HANGAR", 
    "IN_HANGAR_ALL_VEHICLES_TAB", 
    "IN_HANGAR_RENT_VEHICLES_TAB", 
    "IN_HANGAR_RESTORE_VEHICLES_TAB", 
    "IN_HANGAR_VIEW", 
    "OFFERS", 
    "OFFERS_VIEW", 
    "PERSONAL_RESERVES", 
    "PERSONAL_RESERVES_VIEW", 
    "SESSION_TIMEOUT", 
    "STORAGE", 
    "STORAGE_CONSUMABLES_TAB", 
    "STORAGE_CREW_BOOKS_TAB", 
    "STORAGE_DEVICES_TAB", 
    "STORAGE_MODULES_TAB", 
    "STORAGE_REGULAR_ITEMS_TAB", 
    "STORAGE_SHELLS_TAB", 
    "STORAGE_VIEW", 
    "VEHICLES_TAB_ALL", 
    "VEHICLES_TAB_RENT", 
    "VEHICLES_TAB_RESTORE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.StorageCategoryStorageViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "as_setTabCounterS", 
    "as_setTabsDataS", 
    "onOpenTab", 
    "setActiveState"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.StorageCategoryStorageViewMeta.as_setTabCounterS

- Kind: method
- Signature: (self, sectionIdx, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.StorageCategoryStorageViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.StorageCategoryStorageViewMeta.as_setTabsDataS

- Kind: method
- Signature: (self, tabs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.StorageCategoryStorageViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.StorageCategoryStorageViewMeta.onOpenTab

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.StorageCategoryStorageViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.StorageCategoryStorageViewMeta.setActiveState

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.StorageCategoryStorageViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.SwitchState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "DISABLED", 
    "ENABLED", 
    "INACTIVE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.VERSION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view._crewBookSortKey

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view._defaultInGroupSortKey

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view._getDeviceCategoriesOrder

- Kind: function
- Signature: (optDevice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view._getTabDataIndexById

- Kind: function
- Signature: (tabID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view._gunsSortKey

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view._optionalDevicesSortKey

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view._shellsSortKey

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.crewBookOrderKey

- Kind: function
- Signature: (item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.showSellDialog

- Kind: function
- Signature: (*args, **kwargs)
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

- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.IStorageNovelty — INHERITS → skeletons.gui.INovelty (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView._destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView._updateTabCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView.getTabsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView.onOpenTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView.setActiveState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView.setActiveTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryStorageView — INHERITS → gui.Scaleform.daapi.view.meta.StorageCategoryStorageViewMeta.StorageCategoryStorageViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._buildItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._getInvVehicleCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._getItemList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._getItemSortKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._getItemTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._getItemTypeIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._getRequestCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._getVoList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._inventoryUpdatesCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView.containItemType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView.scrolledToBottom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.InventoryCategoryView — INHERITS → gui.Scaleform.daapi.view.lobby.storage.category_view.BaseCategoryView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView._RegularInventoryCategoryTabView__onCacheResync (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView._getItemList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView._getItemSortKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView._getItemTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView._getRequestCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView._getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView._sellItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView.setTabId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.RegularInventoryCategoryTabView — INHERITS → gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.STORAGE_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.StorageCategoryStorageViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.StorageCategoryStorageViewMeta.as_setTabCounterS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.StorageCategoryStorageViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.StorageCategoryStorageViewMeta.as_setTabsDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.StorageCategoryStorageViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.StorageCategoryStorageViewMeta.onOpenTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.StorageCategoryStorageViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.StorageCategoryStorageViewMeta.setActiveState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.StorageCategoryStorageViewMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view.SwitchState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view — IMPORTS → copy (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view — IMPORTS → gui.Scaleform.daapi.view.lobby.storage.storage_helpers (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.inventory.inventory_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:27:55Z | runtime_introspection | Read-only REPL inventory: 98 symbols and 91 relationships.
