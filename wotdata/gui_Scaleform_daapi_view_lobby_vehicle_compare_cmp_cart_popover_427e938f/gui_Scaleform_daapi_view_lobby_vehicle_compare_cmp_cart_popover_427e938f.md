# gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover runtime API

- Module: gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:12Z
- Symbols: 213
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "AVAILABLE_NAMES", 
    "IItemsCache", 
    "ILobbyContext", 
    "IVehicleComparisonBasket", 
    "LOG_ERROR", 
    "RES_ICONS", 
    "SortableDAAPIDataProvider", 
    "VEH_COMPARE", 
    "VehicleCompareCartPopover", 
    "VehicleCompareCartPopoverMeta", 
    "_VehicleCompareCartDataProvider", 
    "_ms", 
    "absolute_import", 
    "dependency", 
    "g_prbLoader", 
    "getNationsFilterAssetPath", 
    "getTypeSmallIconPath", 
    "packHeaderColumnData", 
    "showVehicleCompare", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext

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

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket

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

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.addVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.addVehicles

- Kind: method
- Signature: (self, vehCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.applyNewParameters

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.cloneVehicle

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.getVehicleAt

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.getVehiclesCDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.getVehiclesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.getVehiclesPropertiesIter

- Kind: method
- Signature: (self, getter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.isFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.isReadyToAdd

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.maxVehiclesToCompare

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.removeAllVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.removeVehicleByIdx

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.revertVehicleByIdx

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.writeCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29672, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACH

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.boosterBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.boosterIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.boosterQualitySourcePath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.boosterTTBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.get128ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.get128DecorConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.get90ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getAlliance17x19Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getAlliance32x32Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getAlliance32x32InactiveIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getAlliance54x54Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getAllianceGoldIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getAllianceIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getAwardBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getAwardsCarouselIcon

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getBadgeHighlightIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getBadgeStripIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getBlueprintFragment

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getBlueprintTooltipLayout

- Kind: method
- Signature: (cls, totalParts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getBonusHighlight

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getBonusOverlay

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getBusterSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getColorSettingsFilterImage

- Kind: method
- Signature: (cls, filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getContactStatusIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getCrewBookIcon

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getCustomActionImage

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getCustomizationIcon

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getDefaultLeagueIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEpicAchievementIcon

- Kind: method
- Signature: (cls, size, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Kind: method
- Signature: (cls, tipNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardBadgesGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardBattleNum

- Kind: method
- Signature: (cls, cardinality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardBg

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardIcon

- Kind: method
- Signature: (cls, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardNationFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardNationTankFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardPlace

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardRating

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardSignificative

- Kind: method
- Signature: (cls, param, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardTank

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardVehicleClass

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardVehicleLevel

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getExchangeRateBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getFilterLevel

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getFilterNation

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getFilterVehicleType

- Kind: method
- Signature: (cls, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getFreesSheetImg

- Kind: method
- Signature: (cls, branchID, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getItemBonus16x16

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getItemBonus42x42

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getLevelIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getLootBoxBonusIcon

- Kind: method
- Signature: (cls, size, lootBoxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getMapPath

- Kind: method
- Signature: (cls, geometryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getMasteryLevel

- Kind: method
- Signature: (cls, masteryLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getNationEmblemIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getParamsTooltipIcon

- Kind: method
- Signature: (cls, iconType, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPawnedSheetImg

- Kind: method
- Signature: (cls, branchID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPersonalMissionOperation

- Kind: method
- Signature: (cls, id, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPersonalMissionOperationImage

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPersonalMissionOperationState

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPersonalMissionOperationTile

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPersonalMissionVehicleAwardImage

- Kind: method
- Signature: (cls, size, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPersonalMissionVehicleImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPersonalMissionVehiclePathsImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPersonalMissionVehicleSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPrebattleConditionIcon

- Kind: method
- Signature: (cls, conditionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPremiumBonusesSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getQuestDecoration

- Kind: method
- Signature: (cls, decorationId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getRentVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getResource

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getSeasonBGImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getSeasonImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getSeasonShineImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getSpecialIcon

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getTokenImage

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getTokenUndefinedImage

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getTooltipFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getTradeInNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getUniqueVehicleAwardIcon

- Kind: method
- Signature: (cls, size, vehName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getVehicleTypeBigIcon

- Kind: method
- Signature: (cls, type, isElite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getVehicleTypeVPanelIconPath

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.hasPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.maps_icons_battleloading_tips

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.maps_icons_quests_tiles

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.maps_icons_vehicletypes_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.maps_icons_vehicletypes_gold

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.pingStatusIcon

- Kind: method
- Signature: (cls, status, color_blind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.questsStateIconOutline

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.vehicleTypeInactiveOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.vehicleTypeOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.vehicleTypeSilverOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "getSelectedIdxHandler", 
    "pyGetSelectedIdx", 
    "pyRequestItemAt", 
    "pyRequestItemRange", 
    "pySortOn", 
    "sortOnHandler", 
    "sortedCollection"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider.getSelectedIdxHandler

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider.pyGetSelectedIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider.pyRequestItemAt

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider.pyRequestItemRange

- Kind: method
- Signature: (self, startIndex, endIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider.pySortOn

- Kind: method
- Signature: (self, fields, order)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider.sortOnHandler

- Kind: method
- Signature: (self, fieldName, options)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider.sortedCollection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VEH_COMPARE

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

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VEH_COMPARE.cartpopover_configurationtype

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VEH_COMPARE"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_VehicleCompareCartPopover__initControls", 
    "_VehicleCompareCartPopover__onBasketChange", 
    "_VehicleCompareCartPopover__onServerSettingChanged", 
    "_VehicleCompareCartPopover__onVehCmpBasketStateChanged", 
    "_VehicleCompareCartPopover__updateButtonsState", 
    "_dispose", 
    "_populate", 
    "comparisonBasket", 
    "gotoCompareView", 
    "lobbyContext", 
    "onWindowClose", 
    "remove", 
    "removeAll"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.VehicleCompareCartPopoverMeta.VehicleCompareCartPopoverMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover._VehicleCompareCartPopover__initControls

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover._VehicleCompareCartPopover__onBasketChange

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover._VehicleCompareCartPopover__onServerSettingChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover._VehicleCompareCartPopover__onVehCmpBasketStateChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover._VehicleCompareCartPopover__updateButtonsState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover.gotoCompareView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover.onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover.remove

- Kind: method
- Signature: (self, vehId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover.removeAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "as_getDPS", 
    "as_setInitDataS", 
    "as_updateClearBtnPropsS", 
    "as_updateToCmpBtnPropsS", 
    "gotoCompareView", 
    "remove", 
    "removeAll"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta.as_getDPS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta.as_setInitDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta.as_updateClearBtnPropsS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta.as_updateToCmpBtnPropsS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta.gotoCompareView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta.remove

- Kind: method
- Signature: (self, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta.removeAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_VehicleCompareCartDataProvider__basketChanged", 
    "_makeVO", 
    "buildList", 
    "clear", 
    "collection", 
    "comparisonBasket", 
    "emptyItem", 
    "fini", 
    "getSelectedIdx", 
    "getVO", 
    "itemsCache", 
    "pyGetSelectedIdx", 
    "rebuildList", 
    "refreshRandomItems", 
    "refreshSingleItem", 
    "setFlashObject", 
    "setSelectedID"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider._VehicleCompareCartDataProvider__basketChanged

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider._makeVO

- Kind: method
- Signature: (self, vehicleCD, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.buildList

- Kind: method
- Signature: (self, changedVehsCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.collection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.emptyItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.getSelectedIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.getVO

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.pyGetSelectedIdx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.rebuildList

- Kind: method
- Signature: (self, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.refreshRandomItems

- Kind: method
- Signature: (self, indexes, items)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.refreshSingleItem

- Kind: method
- Signature: (self, index, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.setFlashObject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.setSelectedID

- Kind: method
- Signature: (self, selId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._ms

- Kind: function
- Signature: (key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.getNationsFilterAssetPath

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.getTypeSmallIconPath

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.packHeaderColumnData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.showVehicleCompare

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

- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.addVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.addVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.applyNewParameters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.cloneVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.getVehicleAt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.getVehiclesCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.getVehiclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.getVehiclesPropertiesIter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.isAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.isFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.isReadyToAdd (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.removeAllVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.removeVehicleByIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.revertVehicleByIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.writeCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.isLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket.maxVehiclesToCompare (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.IVehicleComparisonBasket — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.RES_ICONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider.getSelectedIdxHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider.pyGetSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider.pyRequestItemAt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider.pyRequestItemRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider.pySortOn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider.sortOnHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider.sortedCollection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.SortableDAAPIDataProvider — INHERITS → gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VEH_COMPARE — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VEH_COMPARE.cartpopover_configurationtype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VEH_COMPARE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta.as_getDPS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta.as_setInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta.as_updateClearBtnPropsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta.as_updateToCmpBtnPropsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta.gotoCompareView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta.remove (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta.removeAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopoverMeta — INHERITS → gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover._VehicleCompareCartPopover__initControls (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover._VehicleCompareCartPopover__onBasketChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover._VehicleCompareCartPopover__onServerSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover._VehicleCompareCartPopover__onVehCmpBasketStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover._VehicleCompareCartPopover__updateButtonsState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover.gotoCompareView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover.remove (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover.removeAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover.VehicleCompareCartPopover — INHERITS → gui.Scaleform.daapi.view.meta.VehicleCompareCartPopoverMeta.VehicleCompareCartPopoverMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider._VehicleCompareCartDataProvider__basketChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider._makeVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.emptyItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.getSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.pyGetSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.rebuildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.refreshRandomItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.refreshSingleItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.setFlashObject (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.setSelectedID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider.collection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover._VehicleCompareCartDataProvider — INHERITS → gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_compare.cmp_cart_popover — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:12Z | runtime_introspection | Read-only REPL inventory: 213 symbols and 208 relationships.
