# gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter runtime API

- Module: gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:11Z
- Symbols: 114
- Resources: 0

## Runtime symbols

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "BaseMenuEntrySubPresenter", 
    "EntryStateWithReason", 
    "IGlobalListener", 
    "IItemsCache", 
    "IWotPlusController", 
    "PRO_BOOST_PDATA_KEY", 
    "ProBoostUtils", 
    "R", 
    "RS_TIER", 
    "STORE_CONSTANTS", 
    "VehicleMenuModel", 
    "WotPlusEntrySubPresenter", 
    "_ProBoostConfirmDialogParams", 
    "_ProBoostSwitchDialogParams", 
    "_ProBoostSwitchDialogVehicleParams", 
    "absolute_import", 
    "dependency", 
    "g_currentVehicle", 
    "getIconShopResource", 
    "getItemByCompactDescr", 
    "int2roman", 
    "replaceHyphenToUnderscore", 
    "showProBoostConfirmDialog", 
    "showProBoostSwitchDialog", 
    "time", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.BaseMenuEntrySubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_BaseMenuEntrySubPresenter__hangarSpace", 
    "_cameraController", 
    "_getMenuEntryState", 
    "_getState", 
    "onNavigate", 
    "packEntry"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.BaseMenuEntrySubPresenter._cameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.BaseMenuEntrySubPresenter"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.BaseMenuEntrySubPresenter._getMenuEntryState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.BaseMenuEntrySubPresenter"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.BaseMenuEntrySubPresenter._getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.BaseMenuEntrySubPresenter"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.BaseMenuEntrySubPresenter.onNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.BaseMenuEntrySubPresenter"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.BaseMenuEntrySubPresenter.packEntry

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.BaseMenuEntrySubPresenter"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.EntryStateWithReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IGlobalListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IGlobalListener.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IGlobalListener"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IGlobalListener.onPrbEntitySwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IGlobalListener"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IGlobalListener.startGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IGlobalListener"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IGlobalListener.stopGlobalListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IGlobalListener"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IItemsCache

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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IItemsCache"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IItemsCache"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IItemsCache"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IItemsCache"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IItemsCache"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IItemsCache"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IItemsCache"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "activateProBoostOnVehicle", 
    "activateWotPlusDev", 
    "canBeProBoosted", 
    "getActiveSubscriptionPlatform", 
    "getBillingPeriod", 
    "getCrewAssistOrderSets", 
    "getExclusiveVehicles", 
    "getExpiryTime", 
    "getFormattedDailyAttendanceBonuses", 
    "getGoldReserve", 
    "getMostPopularOptDevicesLoadout", 
    "getNextBillingTime", 
    "getOptDeviceAssistPresets", 
    "getProBoostActivationTime", 
    "getProBoostedVehicleInvID", 
    "getSRCAssetManager", 
    "getServiceRecordBackgroundID", 
    "getServiceRecordRibbonID", 
    "getSettingsStorage", 
    "getStartTime", 
    "getState", 
    "getTier", 
    "getVehicleIDWithIdleXP", 
    "hasCrewAssistOrderSets", 
    "hasOptDeviceAssistLoadout", 
    "hasSteamSubscription", 
    "hasSubscription", 
    "hasVehicleCrewIdleXP", 
    "isCrewAssistEnabled", 
    "isDailyAttendanceQuest", 
    "isFreeToDemount", 
    "isSubscriptionBoughtViaPlatform", 
    "isWotPlusVisible", 
    "onAttendanceUpdated", 
    "onDailyAttendanceUpdate", 
    "onDataChanged", 
    "onEnabledStatusChanged", 
    "onPendingRentChanged", 
    "onProBoostCooldownIsFinished", 
    "processSwitchNotifications", 
    "selectIdleCrewXPVehicle", 
    "simulateNewGameDay", 
    "simulateWGMoneyBalanceUpdate", 
    "toggleWotPlusDev", 
    "validateCrewAssistOrderSets"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.activateProBoostOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.activateWotPlusDev

- Kind: method
- Signature: (self, expirySecondsInFuture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.canBeProBoosted

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.getActiveSubscriptionPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.getBillingPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.getCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.getFormattedDailyAttendanceBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.getGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.getMostPopularOptDevicesLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.getNextBillingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.getOptDeviceAssistPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.getProBoostActivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.getProBoostedVehicleInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.getSRCAssetManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.getServiceRecordBackgroundID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.getServiceRecordRibbonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.getSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.getVehicleIDWithIdleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.hasCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.hasOptDeviceAssistLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.hasSteamSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.hasSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.hasVehicleCrewIdleXP

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.isCrewAssistEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.isDailyAttendanceQuest

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.isFreeToDemount

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.isSubscriptionBoughtViaPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.isWotPlusVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.onDailyAttendanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.selectIdleCrewXPVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.simulateNewGameDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.simulateWGMoneyBalanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.toggleWotPlusDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.validateCrewAssistOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.PRO_BOOST_PDATA_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.ProBoostUtils

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_QUEUE_TYPE_TO_ARENA_BONUS_TYPES", 
    "isGameModeCompatibleForProBoost"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.ProBoostUtils.isGameModeCompatibleForProBoost

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.ProBoostUtils"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.RS_TIER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.STORE_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 64, 
  "attribute_names": [
    "ACTION_CARD_NORMAL_SELECT_FRAME_LABEL", 
    "ACTION_CARD_SMALL_SELECT_FRAME_LABEL", 
    "ACTION_EMPTY_LINKAGE", 
    "ALL_FILTER_NAME", 
    "ALL_KIND_FIT", 
    "ARMOR_PIERCING_CR_SHELL", 
    "ARMOR_PIERCING_SHELL", 
    "AT_SPG_FILTER_NAME", 
    "BATTLE_BOOSTER", 
    "BATTLE_BOOSTER_FILTER_VO_CLASS", 
    "BROCKEN_EXTRA_NAME", 
    "CHASSIS_MODULE_NAME", 
    "CREW_BOOKS", 
    "CREW_BOOK_FILTER_VO_CLASS", 
    "CURRENT_VEHICLE_ARTEFACT_FIT", 
    "CURRENT_VEHICLE_SHELL_FIT", 
    "ENGINE_MODULE_NAME", 
    "EQUIPMENT", 
    "EXT_FIT_ITEMS_FILTERS_VO_CLASS", 
    "FIT_ITEMS_FILTERS_VO_CLASS", 
    "FOR_BROCHURE_FIT", 
    "FOR_CREW_BOOK_FIT", 
    "FOR_CREW_FIT", 
    "FOR_EQUIPMENT_FIT", 
    "FOR_GUIDE_FIT", 
    "FOR_PERSONAL_BOOK_FIT", 
    "GUN_MODULE_NAME", 
    "HEAVY_TANK_FILTER_NAME", 
    "HIGH_EXPLOSIVE_SHELL", 
    "HOLLOW_CHARGE_SHELL", 
    "ICON_SIZE_LARGE", 
    "ICON_SIZE_MEDIUM", 
    "ICON_SIZE_SMALL", 
    "INVENTORY", 
    "INVENTORY_VEHICLE_SHELL_FIT", 
    "IN_HANGAR_EXTRA_NAME", 
    "LIGHT_TANK_FILTER_NAME", 
    "LOCKED_EXTRA_NAME", 
    "MEDIUM_TANK_FILTER_NAME", 
    "MODULE", 
    "MY_VEHICLES_ARTEFACT_FIT", 
    "MY_VEHICLES_SHELL_FIT", 
    "ON_VEHICLE_EXTRA_NAME", 
    "OPTIONAL_DEVICE", 
    "OTHER_VEHICLES_ARTEFACT_FIT", 
    "OTHER_VEHICLES_SHELL_FIT", 
    "PREMIUM_IGR_EXTRA_NAME", 
    "RADIO_MODULE_NAME", 
    "RENTALS_EXTRA_NAME", 
    "RESTORE_VEHICLE", 
    "SHELL", 
    "SHOP", 
    "SHOP_VEHICLES_FILTERS_VO_CLASS", 
    "SPG_FILTER_NAME", 
    "STORE", 
    "STORE_ACTIONS", 
    "TRADE_IN_VEHICLE", 
    "TURRET_MODULE_NAME", 
    "VEHICLE", 
    "VEHICLES_FILTERS_VO_CLASS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.VehicleMenuModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "BATTLE_NEEDED", 
    "CREW_MEMBERS_RETIRED", 
    "CRITICAL", 
    "DISABLED", 
    "ENABLED", 
    "PRO_BOOST_TOOLTIP_ACTIVE", 
    "PRO_BOOST_TOOLTIP_INCOMPATIBLE_MODE", 
    "PRO_BOOST_TOOLTIP_INCOMPATIBLE_VEHICLE", 
    "PRO_BOOST_TOOLTIP_LOCKED", 
    "PRO_BOOST_TOOLTIP_LOCKED_ACTIVE", 
    "UNAVAILABLE", 
    "WARNING", 
    "_initialize", 
    "getMenuEntries", 
    "getMenuEntriesType", 
    "onNavigate", 
    "setMenuEntries"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.VehicleMenuModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.VehicleMenuModel"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.VehicleMenuModel.getMenuEntries

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.VehicleMenuModel"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.VehicleMenuModel.getMenuEntriesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.VehicleMenuModel"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.VehicleMenuModel.setMenuEntries

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.VehicleMenuModel"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.WotPlusEntrySubPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_WotPlusEntrySubPresenter__getType48x48IconResource", 
    "_WotPlusEntrySubPresenter__getVehicleSwitchWindowParams", 
    "_WotPlusEntrySubPresenter__itemsCache", 
    "_WotPlusEntrySubPresenter__onProBoostCooldownIsFinished", 
    "_WotPlusEntrySubPresenter__onProBoostDataChanged", 
    "_WotPlusEntrySubPresenter__wotPlusCtrl", 
    "_getEvents", 
    "_getState", 
    "onNavigate", 
    "onPrbEntitySwitched"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.BaseMenuEntrySubPresenter", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.WotPlusEntrySubPresenter._WotPlusEntrySubPresenter__getType48x48IconResource

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.WotPlusEntrySubPresenter"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.WotPlusEntrySubPresenter._WotPlusEntrySubPresenter__getVehicleSwitchWindowParams

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.WotPlusEntrySubPresenter"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.WotPlusEntrySubPresenter._WotPlusEntrySubPresenter__onProBoostCooldownIsFinished

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.WotPlusEntrySubPresenter"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.WotPlusEntrySubPresenter._WotPlusEntrySubPresenter__onProBoostDataChanged

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.WotPlusEntrySubPresenter"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.WotPlusEntrySubPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.WotPlusEntrySubPresenter"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.WotPlusEntrySubPresenter._getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.WotPlusEntrySubPresenter"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.WotPlusEntrySubPresenter.onNavigate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.WotPlusEntrySubPresenter"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.WotPlusEntrySubPresenter.onPrbEntitySwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.WotPlusEntrySubPresenter"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostConfirmDialogParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

confirmDialogParams(vehicleName, cooldown, bonusPercentage)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "bonusPercentage", 
    "cooldown", 
    "vehicleName"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostConfirmDialogParams._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostConfirmDialogParams"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostConfirmDialogParams._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new confirmDialogParams object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostConfirmDialogParams"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostConfirmDialogParams._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new confirmDialogParams object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostConfirmDialogParams"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostConfirmDialogParams.bonusPercentage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostConfirmDialogParams"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostConfirmDialogParams.cooldown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostConfirmDialogParams"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostConfirmDialogParams.vehicleName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostConfirmDialogParams"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_ProBoostSwitchDialogParams(vehicleFrom, vehicleTo, cooldown, bonusPercentage)

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "bonusPercentage", 
    "cooldown", 
    "vehicleFrom", 
    "vehicleTo"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogParams._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogParams"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogParams._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _ProBoostSwitchDialogParams object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogParams"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogParams._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _ProBoostSwitchDialogParams object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogParams"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogParams.bonusPercentage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogParams"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogParams.cooldown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogParams"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogParams.vehicleFrom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogParams"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogParams.vehicleTo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogParams"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogVehicleParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_ProBoostSwitchDialogVehicleParams(vehicleItemImagePath, vehicleName, vehicleTier, vehicleIcon)

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "vehicleIcon", 
    "vehicleItemImagePath", 
    "vehicleName", 
    "vehicleTier"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogVehicleParams._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogVehicleParams"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogVehicleParams._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _ProBoostSwitchDialogVehicleParams object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogVehicleParams"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogVehicleParams._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _ProBoostSwitchDialogVehicleParams object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogVehicleParams"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogVehicleParams.vehicleIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogVehicleParams"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogVehicleParams.vehicleItemImagePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogVehicleParams"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogVehicleParams.vehicleName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogVehicleParams"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogVehicleParams.vehicleTier

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogVehicleParams"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.g_currentVehicle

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

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.getIconShopResource

- Kind: function
- Signature: (vehicleName, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.getItemByCompactDescr

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.int2roman

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.replaceHyphenToUnderscore

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.showProBoostConfirmDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.showProBoostSwitchDialog

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.time

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

time() -> floating point number

Return the current time in seconds since the Epoch.
Fractions of a second may be present if the system clock provides them.

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.wg_await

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

- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.BaseMenuEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.BaseMenuEntrySubPresenter._getMenuEntryState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.BaseMenuEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.BaseMenuEntrySubPresenter._getState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.BaseMenuEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.BaseMenuEntrySubPresenter.onNavigate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.BaseMenuEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.BaseMenuEntrySubPresenter.packEntry (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.BaseMenuEntrySubPresenter — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.BaseMenuEntrySubPresenter._cameraController (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.BaseMenuEntrySubPresenter — INHERITS → frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.EntryStateWithReason — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IGlobalListener — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IGlobalListener — INHERITS → gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IItemsCache — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IItemsCache — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IItemsCache — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IItemsCache — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.getState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.getTier (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.IWotPlusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.ProBoostUtils — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.ProBoostUtils.isGameModeCompatibleForProBoost (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.ProBoostUtils — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.STORE_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.VehicleMenuModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.VehicleMenuModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.VehicleMenuModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.VehicleMenuModel.getMenuEntries (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.VehicleMenuModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.VehicleMenuModel.getMenuEntriesType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.VehicleMenuModel — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.VehicleMenuModel.setMenuEntries (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.VehicleMenuModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.WotPlusEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.WotPlusEntrySubPresenter._WotPlusEntrySubPresenter__getType48x48IconResource (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.WotPlusEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.WotPlusEntrySubPresenter._WotPlusEntrySubPresenter__getVehicleSwitchWindowParams (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.WotPlusEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.WotPlusEntrySubPresenter._WotPlusEntrySubPresenter__onProBoostCooldownIsFinished (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.WotPlusEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.WotPlusEntrySubPresenter._WotPlusEntrySubPresenter__onProBoostDataChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.WotPlusEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.WotPlusEntrySubPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.WotPlusEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.WotPlusEntrySubPresenter._getState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.WotPlusEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.WotPlusEntrySubPresenter.onNavigate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.WotPlusEntrySubPresenter — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.WotPlusEntrySubPresenter.onPrbEntitySwitched (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.WotPlusEntrySubPresenter — INHERITS → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter.BaseMenuEntrySubPresenter (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter.WotPlusEntrySubPresenter — INHERITS → gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostConfirmDialogParams — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostConfirmDialogParams._asdict (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostConfirmDialogParams — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostConfirmDialogParams._make (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostConfirmDialogParams — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostConfirmDialogParams._replace (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostConfirmDialogParams — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostConfirmDialogParams.bonusPercentage (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostConfirmDialogParams — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostConfirmDialogParams.cooldown (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostConfirmDialogParams — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostConfirmDialogParams.vehicleName (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostConfirmDialogParams — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogParams — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogParams._asdict (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogParams — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogParams._make (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogParams — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogParams._replace (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogParams — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogParams.bonusPercentage (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogParams — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogParams.cooldown (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogParams — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogParams.vehicleFrom (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogParams — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogParams.vehicleTo (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogParams — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogVehicleParams — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogVehicleParams._asdict (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogVehicleParams — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogVehicleParams._make (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogVehicleParams — DECLARES_METHOD → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogVehicleParams._replace (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogVehicleParams — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogVehicleParams.vehicleIcon (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogVehicleParams — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogVehicleParams.vehicleItemImagePath (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogVehicleParams — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogVehicleParams.vehicleName (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogVehicleParams — DECLARES_PROPERTY → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogVehicleParams.vehicleTier (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter._ProBoostSwitchDialogVehicleParams — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:59:15Z | runtime_introspection | Read-only REPL inventory: 114 symbols and 109 relationships.
