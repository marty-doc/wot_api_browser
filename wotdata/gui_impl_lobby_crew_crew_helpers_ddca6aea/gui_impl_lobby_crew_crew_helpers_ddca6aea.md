# gui.impl.lobby.crew.crew_helpers runtime API

- Module: gui.impl.lobby.crew.crew_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:56:16Z
- Symbols: 55
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.crew_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "IItemsCache", 
    "IWotPlusController", 
    "_getVehicleFromTankman", 
    "_logger", 
    "getTankmanCrewAssistOrderSets", 
    "logging", 
    "model_setters", 
    "quick_training_selection_data", 
    "replace_none_kwargs", 
    "skill_formatters", 
    "skill_helpers", 
    "skill_model_setup", 
    "sort_helpers", 
    "stepper_calculator", 
    "tankmanHasCrewAssistOrderSets", 
    "tankman_helpers", 
    "typing"
  ]
}

### gui.impl.lobby.crew.crew_helpers.IItemsCache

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

### gui.impl.lobby.crew.crew_helpers.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IItemsCache"
}

### gui.impl.lobby.crew.crew_helpers.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IItemsCache"
}

### gui.impl.lobby.crew.crew_helpers.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IItemsCache"
}

### gui.impl.lobby.crew.crew_helpers.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IItemsCache"
}

### gui.impl.lobby.crew.crew_helpers.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IItemsCache"
}

### gui.impl.lobby.crew.crew_helpers.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IItemsCache"
}

### gui.impl.lobby.crew.crew_helpers.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IItemsCache"
}

### gui.impl.lobby.crew.crew_helpers.IWotPlusController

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

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.activateProBoostOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.activateWotPlusDev

- Kind: method
- Signature: (self, expirySecondsInFuture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.canBeProBoosted

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.getActiveSubscriptionPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.getBillingPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.getCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.getFormattedDailyAttendanceBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.getGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.getMostPopularOptDevicesLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.getNextBillingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.getOptDeviceAssistPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.getProBoostActivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.getProBoostedVehicleInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.getSRCAssetManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.getServiceRecordBackgroundID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.getServiceRecordRibbonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.getSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.getVehicleIDWithIdleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.hasCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.hasOptDeviceAssistLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.hasSteamSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.hasSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.hasVehicleCrewIdleXP

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.isCrewAssistEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.isDailyAttendanceQuest

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.isFreeToDemount

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.isSubscriptionBoughtViaPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.isWotPlusVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.onDailyAttendanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.selectIdleCrewXPVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.simulateNewGameDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.simulateWGMoneyBalanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.toggleWotPlusDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

### gui.impl.lobby.crew.crew_helpers.IWotPlusController.validateCrewAssistOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.IWotPlusController"
}

### gui.impl.lobby.crew.crew_helpers._getVehicleFromTankman

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.crew_helpers._logger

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

### gui.impl.lobby.crew.crew_helpers.getTankmanCrewAssistOrderSets

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.crew.crew_helpers.replace_none_kwargs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.crew_helpers.tankmanHasCrewAssistOrderSets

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

- gui.impl.lobby.crew.crew_helpers.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.IWotPlusController.getState (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.IWotPlusController.getTier (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.IWotPlusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.replace_none_kwargs — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.crew.crew_helpers — IMPORTS → gui.impl.lobby.crew.crew_helpers.model_setters (Runtime module namespace reference)
- gui.impl.lobby.crew.crew_helpers — IMPORTS → gui.impl.lobby.crew.crew_helpers.quick_training_selection_data (Runtime module namespace reference)
- gui.impl.lobby.crew.crew_helpers — IMPORTS → gui.impl.lobby.crew.crew_helpers.skill_formatters (Runtime module namespace reference)
- gui.impl.lobby.crew.crew_helpers — IMPORTS → gui.impl.lobby.crew.crew_helpers.skill_helpers (Runtime module namespace reference)
- gui.impl.lobby.crew.crew_helpers — IMPORTS → gui.impl.lobby.crew.crew_helpers.skill_model_setup (Runtime module namespace reference)
- gui.impl.lobby.crew.crew_helpers — IMPORTS → gui.impl.lobby.crew.crew_helpers.sort_helpers (Runtime module namespace reference)
- gui.impl.lobby.crew.crew_helpers — IMPORTS → gui.impl.lobby.crew.crew_helpers.stepper_calculator (Runtime module namespace reference)
- gui.impl.lobby.crew.crew_helpers — IMPORTS → gui.impl.lobby.crew.crew_helpers.tankman_helpers (Runtime module namespace reference)
- gui.impl.lobby.crew.crew_helpers — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.crew.crew_helpers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:56:16Z | runtime_introspection | Read-only REPL inventory: 55 symbols and 61 relationships.
