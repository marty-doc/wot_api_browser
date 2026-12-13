# gui.impl.lobby.crew.crew_header_tooltip_view runtime API

- Module: gui.impl.lobby.crew.crew_header_tooltip_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:23:34Z
- Symbols: 88
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.crew_header_tooltip_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "CrewHeaderTooltipView", 
    "CrewHeaderTooltipViewModel", 
    "IItemsCache", 
    "IWotPlusController", 
    "IdleCrewBonusEnum", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "_MINUTES_MULTIPLICATOR", 
    "dependency", 
    "getPassiveCrewXPPerMinuteFromAllTiers", 
    "typing"
  ]
}

### gui.impl.lobby.crew.crew_header_tooltip_view.CrewHeaderTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_itemsCache", 
    "_onLoading", 
    "_wotPlusCtrl", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.crew.crew_header_tooltip_view.CrewHeaderTooltipView._onLoading

- Kind: method
- Signature: (self, idleCrewBonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.CrewHeaderTooltipView"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.CrewHeaderTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.CrewHeaderTooltipView"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.CrewHeaderTooltipViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getBonusXpPerFiveMinutes", 
    "getVehicleLvl", 
    "getVehicleName", 
    "getVehicleType", 
    "setBonusXpPerFiveMinutes", 
    "setVehicleLvl", 
    "setVehicleName", 
    "setVehicleType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.crew.idle_crew_bonus.IdleCrewBonus"
  ]
}

### gui.impl.lobby.crew.crew_header_tooltip_view.CrewHeaderTooltipViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.CrewHeaderTooltipViewModel"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.CrewHeaderTooltipViewModel.getBonusXpPerFiveMinutes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.CrewHeaderTooltipViewModel"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.CrewHeaderTooltipViewModel.getVehicleLvl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.CrewHeaderTooltipViewModel"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.CrewHeaderTooltipViewModel.getVehicleName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.CrewHeaderTooltipViewModel"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.CrewHeaderTooltipViewModel.getVehicleType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.CrewHeaderTooltipViewModel"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.CrewHeaderTooltipViewModel.setBonusXpPerFiveMinutes

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.CrewHeaderTooltipViewModel"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.CrewHeaderTooltipViewModel.setVehicleLvl

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.CrewHeaderTooltipViewModel"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.CrewHeaderTooltipViewModel.setVehicleName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.CrewHeaderTooltipViewModel"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.CrewHeaderTooltipViewModel.setVehicleType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.CrewHeaderTooltipViewModel"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.IItemsCache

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

### gui.impl.lobby.crew.crew_header_tooltip_view.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.IItemsCache"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.IItemsCache"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.IItemsCache"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.IItemsCache"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.IItemsCache"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.IItemsCache"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.IItemsCache"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController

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

### gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.activateProBoostOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.activateWotPlusDev

- Kind: method
- Signature: (self, expirySecondsInFuture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.canBeProBoosted

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.getActiveSubscriptionPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.getBillingPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.getCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.getFormattedDailyAttendanceBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.getGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.getMostPopularOptDevicesLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.getNextBillingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.getOptDeviceAssistPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.getProBoostActivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.getProBoostedVehicleInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.getSRCAssetManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.getServiceRecordBackgroundID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.getServiceRecordRibbonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.getSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.getVehicleIDWithIdleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.hasCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.hasOptDeviceAssistLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.hasSteamSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.hasSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.hasVehicleCrewIdleXP

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.isCrewAssistEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.isDailyAttendanceQuest

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.isFreeToDemount

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.isSubscriptionBoughtViaPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.isWotPlusVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.onDailyAttendanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.selectIdleCrewXPVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.simulateNewGameDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.simulateWGMoneyBalanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.toggleWotPlusDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.validateCrewAssistOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.IdleCrewBonusEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ACTIVEONANOTHERVEHICLE", 
    "ACTIVEONCURRENTVEHICLE", 
    "DISABLED", 
    "ENABLED", 
    "INCOMPATIBLEWITHCURRENTVEHICLE", 
    "INVISIBLE", 
    "POSTPROGRESSIONREACHED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.crew.crew_header_tooltip_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.ViewSettings"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.ViewSettings"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.ViewSettings"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.ViewSettings"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.ViewSettings"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.crew_header_tooltip_view.ViewSettings"
}

### gui.impl.lobby.crew.crew_header_tooltip_view._MINUTES_MULTIPLICATOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.crew_header_tooltip_view.getPassiveCrewXPPerMinuteFromAllTiers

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

- gui.impl.lobby.crew.crew_header_tooltip_view.CrewHeaderTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.CrewHeaderTooltipViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.CrewHeaderTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.CrewHeaderTooltipViewModel.getBonusXpPerFiveMinutes (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.CrewHeaderTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.CrewHeaderTooltipViewModel.getVehicleLvl (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.CrewHeaderTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.CrewHeaderTooltipViewModel.getVehicleName (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.CrewHeaderTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.CrewHeaderTooltipViewModel.getVehicleType (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.CrewHeaderTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.CrewHeaderTooltipViewModel.setBonusXpPerFiveMinutes (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.CrewHeaderTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.CrewHeaderTooltipViewModel.setVehicleLvl (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.CrewHeaderTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.CrewHeaderTooltipViewModel.setVehicleName (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.CrewHeaderTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.CrewHeaderTooltipViewModel.setVehicleType (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.CrewHeaderTooltipViewModel — INHERITS → gui.impl.gen.view_models.views.lobby.crew.idle_crew_bonus.IdleCrewBonus (Runtime class __bases__)
- gui.impl.lobby.crew.crew_header_tooltip_view.CrewHeaderTooltipView — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.CrewHeaderTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.CrewHeaderTooltipView — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_header_tooltip_view.CrewHeaderTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.crew_header_tooltip_view.CrewHeaderTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.crew_header_tooltip_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_header_tooltip_view.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.crew_header_tooltip_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_header_tooltip_view.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.crew_header_tooltip_view.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_header_tooltip_view.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.crew_header_tooltip_view.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.getState (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.getTier (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.IWotPlusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.crew.crew_header_tooltip_view.IdleCrewBonusEnum — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.crew.crew_header_tooltip_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.crew_header_tooltip_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.crew.crew_header_tooltip_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.crew.crew_header_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_header_tooltip_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.crew.crew_header_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_header_tooltip_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.crew.crew_header_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_header_tooltip_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.crew.crew_header_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_header_tooltip_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.crew.crew_header_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_header_tooltip_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.crew.crew_header_tooltip_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.crew_header_tooltip_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.crew.crew_header_tooltip_view — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:56:16Z | runtime_introspection | Read-only REPL inventory: 88 symbols and 89 relationships.
