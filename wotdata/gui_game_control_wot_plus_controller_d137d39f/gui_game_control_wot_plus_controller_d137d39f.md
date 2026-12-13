# gui.game_control.wot_plus_controller runtime API

- Module: gui.game_control.wot_plus_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:45:58Z
- Symbols: 322
- Resources: 0

## Runtime symbols

### gui.game_control.wot_plus_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 69, 
  "attribute_names": [
    "AWARDS_SIZES", 
    "AccountCommands", 
    "AsyncReturn", 
    "BigWorld", 
    "CallbackDelayer", 
    "CurtailingAwardsComposer", 
    "Enum", 
    "Event", 
    "IDLE_CREW_VEH_INV_ID", 
    "IDLE_CREW_XP_PDATA_KEY", 
    "IItemsCache", 
    "ISteamCompletionController", 
    "ISystemMessages", 
    "IUserSubscriptionsFetchController", 
    "IWotPlusController", 
    "LOG_ERROR_DEV", 
    "NotificationTypeTemplate", 
    "ONE_DAY", 
    "ONE_MINUTE", 
    "PIGGY_BANK_PDATA_KEY", 
    "PRO_BOOSTED_VEHICLE", 
    "PRO_BOOST_ACTIVATION_TIME", 
    "PRO_BOOST_PDATA_KEY", 
    "R", 
    "RENEWABLE_SUBSCRIPTION_ENTITLEMENTS", 
    "REQ_CRITERIA", 
    "RS_EXPIRATION_TIME", 
    "RS_SR_BACKGROUND", 
    "RS_SR_RIBBON", 
    "RS_TIER", 
    "SCH_CLIENT_MSG_TYPE", 
    "SUBSCRIPTION_CANCEL_STATUSES", 
    "SUBSCRIPTION_DURATION_LENGTH", 
    "ServiceRecordAssetManager", 
    "SimpleBonus", 
    "SubscriptionRequestPlatform", 
    "SubscriptionSettingsStorage", 
    "SubscriptionStatus", 
    "SystemMessages", 
    "UserSubscription", 
    "WotPlusAssistant", 
    "WotPlusController", 
    "WotPlusPeriodicityEnum", 
    "WotPlusState", 
    "WotPlusTier", 
    "_ProBoostMixin", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "condition", 
    "constants", 
    "dependency", 
    "findFirst", 
    "g_currentVehicle", 
    "g_playerEvents", 
    "logging", 
    "renewableSubscriptionsConfigSchema", 
    "settings", 
    "synchronizeDicts", 
    "time", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.game_control.wot_plus_controller.AWARDS_SIZES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BIG", 
    "S232X174", 
    "SMALL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.game_control.wot_plus_controller.AsyncReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### gui.game_control.wot_plus_controller.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### gui.game_control.wot_plus_controller.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.CallbackDelayer"
}

### gui.game_control.wot_plus_controller.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.CallbackDelayer"
}

### gui.game_control.wot_plus_controller.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.CallbackDelayer"
}

### gui.game_control.wot_plus_controller.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.CallbackDelayer"
}

### gui.game_control.wot_plus_controller.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.CallbackDelayer"
}

### gui.game_control.wot_plus_controller.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.CallbackDelayer"
}

### gui.game_control.wot_plus_controller.CurtailingAwardsComposer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_getShortBonusesData", 
    "_isMergeAllow", 
    "_packBonus", 
    "_packBonuses", 
    "_packMergedBonuses", 
    "getShortBonusesData"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.QuestsBonusComposer"
  ]
}

### gui.game_control.wot_plus_controller.CurtailingAwardsComposer._getShortBonusesData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.CurtailingAwardsComposer"
}

### gui.game_control.wot_plus_controller.CurtailingAwardsComposer._isMergeAllow

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.CurtailingAwardsComposer"
}

### gui.game_control.wot_plus_controller.CurtailingAwardsComposer._packBonus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.CurtailingAwardsComposer"
}

### gui.game_control.wot_plus_controller.CurtailingAwardsComposer._packBonuses

- Kind: method
- Signature: (self, preformattedBonuses, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.CurtailingAwardsComposer"
}

### gui.game_control.wot_plus_controller.CurtailingAwardsComposer._packMergedBonuses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.CurtailingAwardsComposer"
}

### gui.game_control.wot_plus_controller.CurtailingAwardsComposer.getShortBonusesData

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.CurtailingAwardsComposer"
}

### gui.game_control.wot_plus_controller.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.wot_plus_controller.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.Enum"
}

### gui.game_control.wot_plus_controller.Event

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

### gui.game_control.wot_plus_controller.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.Event"
}

### gui.game_control.wot_plus_controller.IDLE_CREW_VEH_INV_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.wot_plus_controller.IDLE_CREW_XP_PDATA_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.wot_plus_controller.IItemsCache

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

### gui.game_control.wot_plus_controller.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus_controller.IItemsCache"
}

### gui.game_control.wot_plus_controller.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.IItemsCache"
}

### gui.game_control.wot_plus_controller.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.IItemsCache"
}

### gui.game_control.wot_plus_controller.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus_controller.IItemsCache"
}

### gui.game_control.wot_plus_controller.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.IItemsCache"
}

### gui.game_control.wot_plus_controller.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.IItemsCache"
}

### gui.game_control.wot_plus_controller.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus_controller.IItemsCache"
}

### gui.game_control.wot_plus_controller.ISteamCompletionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "isAddEmailOverlayShown", 
    "isConfirmEmailOverlayAllowed", 
    "isLockNotificationManagerNeeded", 
    "isSteamAccount", 
    "setAddEmailOverlayShown", 
    "setConfirmEmailOverlayAllowed"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.wot_plus_controller.ISteamCompletionController.isAddEmailOverlayShown

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus_controller.ISteamCompletionController"
}

### gui.game_control.wot_plus_controller.ISteamCompletionController.isConfirmEmailOverlayAllowed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus_controller.ISteamCompletionController"
}

### gui.game_control.wot_plus_controller.ISteamCompletionController.isLockNotificationManagerNeeded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus_controller.ISteamCompletionController"
}

### gui.game_control.wot_plus_controller.ISteamCompletionController.isSteamAccount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus_controller.ISteamCompletionController"
}

### gui.game_control.wot_plus_controller.ISteamCompletionController.setAddEmailOverlayShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.ISteamCompletionController"
}

### gui.game_control.wot_plus_controller.ISteamCompletionController.setConfirmEmailOverlayAllowed

- Kind: method
- Signature: (self, isAllowed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.ISteamCompletionController"
}

### gui.game_control.wot_plus_controller.ISystemMessages

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "destroy", 
    "init", 
    "proto", 
    "pushI18nMessage", 
    "pushMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.wot_plus_controller.ISystemMessages.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.ISystemMessages"
}

### gui.game_control.wot_plus_controller.ISystemMessages.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.ISystemMessages"
}

### gui.game_control.wot_plus_controller.ISystemMessages.proto

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus_controller.ISystemMessages"
}

### gui.game_control.wot_plus_controller.ISystemMessages.pushI18nMessage

- Kind: method
- Signature: (self, key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.ISystemMessages"
}

### gui.game_control.wot_plus_controller.ISystemMessages.pushMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.ISystemMessages"
}

### gui.game_control.wot_plus_controller.IUserSubscriptionsFetchController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "skeletons.gui.platform.controller.IPlatformRequestController"
  ]
}

### gui.game_control.wot_plus_controller.IWotPlusController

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

### gui.game_control.wot_plus_controller.IWotPlusController.activateProBoostOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

### gui.game_control.wot_plus_controller.IWotPlusController.activateWotPlusDev

- Kind: method
- Signature: (self, expirySecondsInFuture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

### gui.game_control.wot_plus_controller.IWotPlusController.canBeProBoosted

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

### gui.game_control.wot_plus_controller.IWotPlusController.getActiveSubscriptionPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

### gui.game_control.wot_plus_controller.IWotPlusController.getBillingPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

### gui.game_control.wot_plus_controller.IWotPlusController.getCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

### gui.game_control.wot_plus_controller.IWotPlusController.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

### gui.game_control.wot_plus_controller.IWotPlusController.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

### gui.game_control.wot_plus_controller.IWotPlusController.getFormattedDailyAttendanceBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

### gui.game_control.wot_plus_controller.IWotPlusController.getGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

### gui.game_control.wot_plus_controller.IWotPlusController.getMostPopularOptDevicesLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

### gui.game_control.wot_plus_controller.IWotPlusController.getNextBillingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

### gui.game_control.wot_plus_controller.IWotPlusController.getOptDeviceAssistPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

### gui.game_control.wot_plus_controller.IWotPlusController.getProBoostActivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

### gui.game_control.wot_plus_controller.IWotPlusController.getProBoostedVehicleInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

### gui.game_control.wot_plus_controller.IWotPlusController.getSRCAssetManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

### gui.game_control.wot_plus_controller.IWotPlusController.getServiceRecordBackgroundID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

### gui.game_control.wot_plus_controller.IWotPlusController.getServiceRecordRibbonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

### gui.game_control.wot_plus_controller.IWotPlusController.getSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

### gui.game_control.wot_plus_controller.IWotPlusController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

### gui.game_control.wot_plus_controller.IWotPlusController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

### gui.game_control.wot_plus_controller.IWotPlusController.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

### gui.game_control.wot_plus_controller.IWotPlusController.getVehicleIDWithIdleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

### gui.game_control.wot_plus_controller.IWotPlusController.hasCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

### gui.game_control.wot_plus_controller.IWotPlusController.hasOptDeviceAssistLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

### gui.game_control.wot_plus_controller.IWotPlusController.hasSteamSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

### gui.game_control.wot_plus_controller.IWotPlusController.hasSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

### gui.game_control.wot_plus_controller.IWotPlusController.hasVehicleCrewIdleXP

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

### gui.game_control.wot_plus_controller.IWotPlusController.isCrewAssistEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

### gui.game_control.wot_plus_controller.IWotPlusController.isDailyAttendanceQuest

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

### gui.game_control.wot_plus_controller.IWotPlusController.isFreeToDemount

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

### gui.game_control.wot_plus_controller.IWotPlusController.isSubscriptionBoughtViaPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

### gui.game_control.wot_plus_controller.IWotPlusController.isWotPlusVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

### gui.game_control.wot_plus_controller.IWotPlusController.onDailyAttendanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

### gui.game_control.wot_plus_controller.IWotPlusController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

### gui.game_control.wot_plus_controller.IWotPlusController.selectIdleCrewXPVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

### gui.game_control.wot_plus_controller.IWotPlusController.simulateNewGameDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

### gui.game_control.wot_plus_controller.IWotPlusController.simulateWGMoneyBalanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

### gui.game_control.wot_plus_controller.IWotPlusController.toggleWotPlusDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

### gui.game_control.wot_plus_controller.IWotPlusController.validateCrewAssistOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.IWotPlusController"
}

### gui.game_control.wot_plus_controller.LOG_ERROR_DEV

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.wot_plus_controller.NotificationTypeTemplate

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "ADDITIONAL_XP", 
    "BADGE", 
    "BATTLE_BONUSES", 
    "BATTLE_PASS", 
    "CREW_ASSISTANT", 
    "DAILY_ATTENDACES", 
    "EXCLUDED_MAPS", 
    "FREE_DEMOUNT", 
    "GOLD_RESERVES", 
    "OPTIONAL_DEVICES_ASSISTANT", 
    "PASSIVE_XP", 
    "PRO_BOOST", 
    "SERVICE_RECORD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getDisable", 
    "getEnable"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.wot_plus_controller.NotificationTypeTemplate.getDisable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus_controller.NotificationTypeTemplate"
}

### gui.game_control.wot_plus_controller.NotificationTypeTemplate.getEnable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus_controller.NotificationTypeTemplate"
}

### gui.game_control.wot_plus_controller.ONE_DAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_control.wot_plus_controller.ONE_MINUTE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_control.wot_plus_controller.PIGGY_BANK_PDATA_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.wot_plus_controller.PRO_BOOSTED_VEHICLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.wot_plus_controller.PRO_BOOST_ACTIVATION_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.wot_plus_controller.PRO_BOOST_PDATA_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.wot_plus_controller.RENEWABLE_SUBSCRIPTION_ENTITLEMENTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL_TYPES", 
    "CORE", 
    "PRO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.wot_plus_controller.REQ_CRITERIA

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

### gui.game_control.wot_plus_controller.REQ_CRITERIA.CUSTOM

- Kind: method
- Signature: (predicate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.REQ_CRITERIA"
}

### gui.game_control.wot_plus_controller.REQ_CRITERIA.INNATION_IDS

- Kind: method
- Signature: (innationIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.REQ_CRITERIA"
}

### gui.game_control.wot_plus_controller.REQ_CRITERIA.IN_CD_LIST

- Kind: method
- Signature: (itemsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.REQ_CRITERIA"
}

### gui.game_control.wot_plus_controller.REQ_CRITERIA.ITEM_TYPES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.REQ_CRITERIA"
}

### gui.game_control.wot_plus_controller.REQ_CRITERIA.ITEM_TYPES_NAMES

- Kind: method
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.REQ_CRITERIA"
}

### gui.game_control.wot_plus_controller.REQ_CRITERIA.NATIONS

- Kind: method
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.REQ_CRITERIA"
}

### gui.game_control.wot_plus_controller.REQ_CRITERIA.TYPE_CRITERIA

- Kind: method
- Signature: (itemsTypeID, condition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.REQ_CRITERIA"
}

### gui.game_control.wot_plus_controller.RS_EXPIRATION_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.wot_plus_controller.RS_SR_BACKGROUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.wot_plus_controller.RS_SR_RIBBON

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.wot_plus_controller.RS_TIER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.wot_plus_controller.SCH_CLIENT_MSG_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "ACHIEVEMENTS20_EARNING_SM_TYPE", 
    "ACHIEVEMENTS20_SM_TYPE", 
    "ACTION_NOTIFY_TYPE", 
    "AOGAS_NOTIFY_TYPE", 
    "BATTLE_MATTERS_BATTLE_AWARD", 
    "BATTLE_MATTERS_TOKEN_AWARD", 
    "BLUEPRINTS_CONVERT_SALE", 
    "COLLECTOR20_REWARD_RECEIVED", 
    "COMP7_LIGHT_PROGRESSION_NOTIFICATIONS", 
    "FREE_XP_RESERVE_SWITCH", 
    "FUN_RANDOM_NOTIFICATIONS", 
    "FUN_RANDOM_PROGRESSION", 
    "GF_SM_TYPE", 
    "GRINCH_CONGRATULATIONS_MESSAGE", 
    "GRINCH_EVENT_PROGRESSION", 
    "GRINCH_EVENT_STATE", 
    "HO_COLLECTING_MESSAGE", 
    "HO_COLLECTION_REWARD_MESSAGE", 
    "HO_CURRENCY_FINANCIAL_OPERATION_MESSAGE", 
    "HO_EVENT_BUTTON_MESSAGE", 
    "HO_GUEST_QUEST_COMPLETED_MESSAGE", 
    "HO_RESOURCES_CONVERTED_MESSAGE", 
    "HO_SACK_BOUGHT_MESSAGE", 
    "INTEGRATED_AUCTION_LOST_RATE", 
    "KOREA_PARENTAL_CONTROL_TYPE", 
    "MAPBOX_EVENT_ENDED", 
    "MAPBOX_EVENT_STARTED", 
    "MAPBOX_PROGRESSION_REWARD", 
    "MAPBOX_SURVEY_AVAILABLE", 
    "MASTERY_PURCHASED_MESSAGE", 
    "PERSONAL_RESERVES_FIRST_LOGIN", 
    "PERSONAL_RESERVES_SOON_EXPIRATION", 
    "PET_SYSTEM_EVENT_CREDITS_AWARD", 
    "PET_SYSYEM_EVENT_ITEMS_AWARD", 
    "PREMIUM_ACCOUNT_EXPIRY_MSG", 
    "SACK_BUNDLE_REWARDS_MESSAGE", 
    "SYS_MSG_TYPE", 
    "TECH_TREE_ACTION_DISCOUNT", 
    "WINBACK_BATTLERESULTS_REWARD", 
    "WINBACK_SELECTABLE_REWARD", 
    "WOTPLUS_FEATURE_DISABLED", 
    "WOTPLUS_SUBSCRIPTION_UNLOCKED", 
    "WOTPLUS_SWITCH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.wot_plus_controller.SUBSCRIPTION_DURATION_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.game_control.wot_plus_controller.ServiceRecordAssetManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_onSyncFinished", 
    "clear", 
    "getBackground", 
    "getDownloadedBackgroundIDs", 
    "getDownloadedBackgrounds", 
    "getDownloadedRibbonIDs", 
    "getDownloadedRibbons", 
    "getRibbon", 
    "init", 
    "isSyncing", 
    "isUsingOfflineMode", 
    "sync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.wot_plus_controller.ServiceRecordAssetManager._onSyncFinished

- Kind: method
- Signature: (self, callback, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.ServiceRecordAssetManager"
}

### gui.game_control.wot_plus_controller.ServiceRecordAssetManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.ServiceRecordAssetManager"
}

### gui.game_control.wot_plus_controller.ServiceRecordAssetManager.getBackground

- Kind: method
- Signature: (self, id_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.ServiceRecordAssetManager"
}

### gui.game_control.wot_plus_controller.ServiceRecordAssetManager.getDownloadedBackgroundIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.ServiceRecordAssetManager"
}

### gui.game_control.wot_plus_controller.ServiceRecordAssetManager.getDownloadedBackgrounds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.ServiceRecordAssetManager"
}

### gui.game_control.wot_plus_controller.ServiceRecordAssetManager.getDownloadedRibbonIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.ServiceRecordAssetManager"
}

### gui.game_control.wot_plus_controller.ServiceRecordAssetManager.getDownloadedRibbons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.ServiceRecordAssetManager"
}

### gui.game_control.wot_plus_controller.ServiceRecordAssetManager.getRibbon

- Kind: method
- Signature: (self, id_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.ServiceRecordAssetManager"
}

### gui.game_control.wot_plus_controller.ServiceRecordAssetManager.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.ServiceRecordAssetManager"
}

### gui.game_control.wot_plus_controller.ServiceRecordAssetManager.isSyncing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.ServiceRecordAssetManager"
}

### gui.game_control.wot_plus_controller.ServiceRecordAssetManager.isUsingOfflineMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.ServiceRecordAssetManager"
}

### gui.game_control.wot_plus_controller.ServiceRecordAssetManager.sync

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.ServiceRecordAssetManager"
}

### gui.game_control.wot_plus_controller.SimpleBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "_SimpleBonus__getCommonAwardsVOs", 
    "_format", 
    "_getWrappedBonusList", 
    "carouselFormat", 
    "format", 
    "formatValue", 
    "formattedList", 
    "getCompensationReason", 
    "getContext", 
    "getDescription", 
    "getIcon", 
    "getIconBySize", 
    "getIconLabel", 
    "getIconResource", 
    "getLightViewModelData", 
    "getList", 
    "getName", 
    "getTooltip", 
    "getTooltipData", 
    "getTooltipIcon", 
    "getValue", 
    "getWrappedEpicBonusList", 
    "getWrappedLootBoxesBonusList", 
    "hasIconFormat", 
    "isCompensation", 
    "isEqual", 
    "isShowInGUI", 
    "itemsCache", 
    "setValue", 
    "updateContext", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.wot_plus_controller.SimpleBonus._SimpleBonus__getCommonAwardsVOs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

### gui.game_control.wot_plus_controller.SimpleBonus._format

- Kind: method
- Signature: (self, styleSubset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

### gui.game_control.wot_plus_controller.SimpleBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

### gui.game_control.wot_plus_controller.SimpleBonus.carouselFormat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

### gui.game_control.wot_plus_controller.SimpleBonus.format

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

### gui.game_control.wot_plus_controller.SimpleBonus.formatValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

### gui.game_control.wot_plus_controller.SimpleBonus.formattedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

### gui.game_control.wot_plus_controller.SimpleBonus.getCompensationReason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

### gui.game_control.wot_plus_controller.SimpleBonus.getContext

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

### gui.game_control.wot_plus_controller.SimpleBonus.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

### gui.game_control.wot_plus_controller.SimpleBonus.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

### gui.game_control.wot_plus_controller.SimpleBonus.getIconBySize

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

### gui.game_control.wot_plus_controller.SimpleBonus.getIconLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

### gui.game_control.wot_plus_controller.SimpleBonus.getIconResource

- Kind: method
- Signature: (self, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

### gui.game_control.wot_plus_controller.SimpleBonus.getLightViewModelData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

### gui.game_control.wot_plus_controller.SimpleBonus.getList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

### gui.game_control.wot_plus_controller.SimpleBonus.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

### gui.game_control.wot_plus_controller.SimpleBonus.getTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

### gui.game_control.wot_plus_controller.SimpleBonus.getTooltipData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

### gui.game_control.wot_plus_controller.SimpleBonus.getTooltipIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

### gui.game_control.wot_plus_controller.SimpleBonus.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

### gui.game_control.wot_plus_controller.SimpleBonus.getWrappedEpicBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

### gui.game_control.wot_plus_controller.SimpleBonus.getWrappedLootBoxesBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

### gui.game_control.wot_plus_controller.SimpleBonus.hasIconFormat

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

### gui.game_control.wot_plus_controller.SimpleBonus.isCompensation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

### gui.game_control.wot_plus_controller.SimpleBonus.isEqual

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

### gui.game_control.wot_plus_controller.SimpleBonus.isShowInGUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

### gui.game_control.wot_plus_controller.SimpleBonus.setValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

### gui.game_control.wot_plus_controller.SimpleBonus.updateContext

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

### gui.game_control.wot_plus_controller.SimpleBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SimpleBonus"
}

### gui.game_control.wot_plus_controller.SubscriptionRequestPlatform

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "STEAM", 
    "UNKNOWN", 
    "WG_PLATFORM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 73, 
  "attribute_names": [
    "_getCurrentTierSettings", 
    "_getEnabledTierSettings", 
    "_getFeatureAvailability", 
    "_getSpecificTierSettings", 
    "_modelProvider", 
    "_tierID", 
    "getAdditionalXPBonusConfig", 
    "getAdditionalXPBonusCount", 
    "getAllProductCodes", 
    "getBadgesConfig", 
    "getBattleBonusesFeatureFactors", 
    "getBattlePassVehiclePointsListForMode", 
    "getBestBattlePassBonusTier", 
    "getCrewXPPerMinute", 
    "getDailyAttendanceQuestPrefix", 
    "getDefCrewXPPerMinute", 
    "getEnabledBadges", 
    "getExcludedMapsCount", 
    "getExclusiveVehicleConfig", 
    "getExclusiveVehicles", 
    "getExclusiveVehiclesCount", 
    "getGoldReserveGain", 
    "getMaxGoldReserveCapacity", 
    "getProBoostApplicableVehiclesLimit", 
    "getProBoostBonusFactors", 
    "getProBoostCompatibleVehicles", 
    "getProBoostCooldown", 
    "getProBoostExcludedTags", 
    "getProductCodesForTier", 
    "getTierAvailableFeatures", 
    "hasVehicleProBoostExcludedTags", 
    "isAdditionalXPBonusAvailable", 
    "isAdditionalXPBonusEnabled", 
    "isBadgesAvailable", 
    "isBadgesEnabled", 
    "isBattleBonusesAvailable", 
    "isBattleBonusesEnabled", 
    "isBattlePassBonusIncludedInAnyTier", 
    "isBattlePassFeatureAvailable", 
    "isBattlePassFeatureEnabled", 
    "isCrewAssistantAvailable", 
    "isCrewAssistantEnabled", 
    "isDailyAttendanceFeatureAvailable", 
    "isDailyAttendanceFeatureEnabled", 
    "isEnabledForSteam", 
    "isExcludedMapFeatureAvailable", 
    "isExcludedMapFeatureEnabled", 
    "isExclusiveVehicleAvailable", 
    "isExclusiveVehicleEnabled", 
    "isFreeDeluxeEquipmentDemountingAvailable", 
    "isFreeDeluxeEquipmentDemountingEnabled", 
    "isFreeEquipmentDemountingAvailable", 
    "isFreeEquipmentDemountingEnabled", 
    "isGoldReserveFeatureAvailable", 
    "isGoldReserveFeatureEnabled", 
    "isOptionalDevicesAssistantAvailable", 
    "isOptionalDevicesAssistantEnabled", 
    "isPassiveCrewXPAvailable", 
    "isPassiveCrewXPEnabled", 
    "isProBoostFeatureAvailable", 
    "isProBoostFeatureEnabled", 
    "isProductEnabledForSteam", 
    "isRenewableSubscriptionEnabled", 
    "isServiceRecordCustomizationAvailable", 
    "isServiceRecordCustomizationEnabled", 
    "isVehicleProBoostCompatible", 
    "iterTier", 
    "reverseIterTiers", 
    "updateTierID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage._getCurrentTierSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage._getEnabledTierSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage._getFeatureAvailability

- Kind: method
- Signature: (self, feature)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage._getSpecificTierSettings

- Kind: method
- Signature: (self, tierID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getAdditionalXPBonusConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getAdditionalXPBonusCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getAllProductCodes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getBadgesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getBattleBonusesFeatureFactors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getBattlePassVehiclePointsListForMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getBestBattlePassBonusTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getCrewXPPerMinute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getDailyAttendanceQuestPrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getDefCrewXPPerMinute

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getEnabledBadges

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getExcludedMapsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getExclusiveVehicleConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getExclusiveVehiclesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getGoldReserveGain

- Kind: method
- Signature: (self, battleType, battleModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getMaxGoldReserveCapacity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getProBoostApplicableVehiclesLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getProBoostBonusFactors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getProBoostCompatibleVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getProBoostCooldown

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getProBoostExcludedTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getProductCodesForTier

- Kind: method
- Signature: (self, tierID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getTierAvailableFeatures

- Kind: method
- Signature: (self, tierID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.hasVehicleProBoostExcludedTags

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isAdditionalXPBonusAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isAdditionalXPBonusEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isBadgesAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isBadgesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isBattleBonusesAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isBattleBonusesEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isBattlePassBonusIncludedInAnyTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isBattlePassFeatureAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isBattlePassFeatureEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isCrewAssistantAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isCrewAssistantEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isDailyAttendanceFeatureAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isDailyAttendanceFeatureEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isEnabledForSteam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isExcludedMapFeatureAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isExcludedMapFeatureEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isExclusiveVehicleAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isExclusiveVehicleEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isFreeDeluxeEquipmentDemountingAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isFreeDeluxeEquipmentDemountingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isFreeEquipmentDemountingAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isFreeEquipmentDemountingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isGoldReserveFeatureAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isGoldReserveFeatureEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isOptionalDevicesAssistantAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isOptionalDevicesAssistantEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isPassiveCrewXPAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isPassiveCrewXPEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isProBoostFeatureAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isProBoostFeatureEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isProductEnabledForSteam

- Kind: method
- Signature: (self, tier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isRenewableSubscriptionEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isServiceRecordCustomizationAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isServiceRecordCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isVehicleProBoostCompatible

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.iterTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.reverseIterTiers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.updateTierID

- Kind: method
- Signature: (self, tierID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.SubscriptionSettingsStorage"
}

### gui.game_control.wot_plus_controller.SubscriptionStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ACTIVE", 
    "GDPR_SUSPENDED", 
    "INACTIVE", 
    "NEW", 
    "NEXT_PAYMENT_UNAVAILABLE", 
    "WAITING_FOR_PURCHASE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.wot_plus_controller.UserSubscription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "billingPeriod", 
    "loadFromData", 
    "nextBillingTime", 
    "platform", 
    "productCode", 
    "status", 
    "subscriptionId"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.wot_plus_controller.UserSubscription.loadFromData

- Kind: method
- Signature: (self, subscriptionData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.UserSubscription"
}

### gui.game_control.wot_plus_controller.WotPlusAssistant

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_LOADOUT_TYPES_TO_REQUEST", 
    "_fetchLoadouts", 
    "addLoadoutType", 
    "clear", 
    "clearWithCacheDelete", 
    "crewAssistant", 
    "destroy", 
    "heatCache", 
    "optDeviceAssistant", 
    "start", 
    "subscriptionValidated"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.wot_plus_controller.WotPlusAssistant._fetchLoadouts

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusAssistant"
}

### gui.game_control.wot_plus_controller.WotPlusAssistant.addLoadoutType

- Kind: method
- Signature: (cls, loadoutType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusAssistant"
}

### gui.game_control.wot_plus_controller.WotPlusAssistant.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusAssistant"
}

### gui.game_control.wot_plus_controller.WotPlusAssistant.clearWithCacheDelete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusAssistant"
}

### gui.game_control.wot_plus_controller.WotPlusAssistant.crewAssistant

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusAssistant"
}

### gui.game_control.wot_plus_controller.WotPlusAssistant.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusAssistant"
}

### gui.game_control.wot_plus_controller.WotPlusAssistant.heatCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusAssistant"
}

### gui.game_control.wot_plus_controller.WotPlusAssistant.optDeviceAssistant

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusAssistant"
}

### gui.game_control.wot_plus_controller.WotPlusAssistant.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusAssistant"
}

### gui.game_control.wot_plus_controller.WotPlusAssistant.subscriptionValidated

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusAssistant"
}

### gui.game_control.wot_plus_controller.WotPlusController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 72, 
  "attribute_names": [
    "_SUBSCRIPTION_INVALIDATE_TIMEOUT", 
    "_cancelScheduledInvalidation", 
    "_invalidateCallback", 
    "_invalidateProBoost", 
    "_invalidateSubscriptionState", 
    "_itemsCache", 
    "_notifyClient", 
    "_onClientUpdate", 
    "_onCmdResponseReceived", 
    "_onConfigModelUpdated", 
    "_onRenewableSubscriptionStatusChanged", 
    "_refreshAssistance", 
    "_resolveSubscriptionAndSteamState", 
    "_scheduleInvalidation", 
    "_steamCompletionCtrl", 
    "_systemMessages", 
    "_userSubscriptionsFetchController", 
    "activateProBoostOnCurrentVehicleDev", 
    "activateProBoostOnVehicle", 
    "activateWotPlusDev", 
    "canBeProBoosted", 
    "fini", 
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
    "giveAttendanceRewardDev", 
    "hasCrewAssistOrderSets", 
    "hasOptDeviceAssistLoadout", 
    "hasSteamSubscription", 
    "hasSubscription", 
    "hasVehicleCrewIdleXP", 
    "ifAccount", 
    "init", 
    "isCrewAssistEnabled", 
    "isDailyAttendanceQuest", 
    "isFreeToDemount", 
    "isSubscriptionBoughtViaPlatform", 
    "isWotPlusVisible", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onDailyAttendanceUpdate", 
    "onDisconnected", 
    "onLobbyStarted", 
    "processSwitchNotifications", 
    "refreshProBoostCooldownDev", 
    "selectIdleCrewXPVehicle", 
    "setWotPlusStateDev", 
    "shouldRedirectToSteam", 
    "simulateNewGameDay", 
    "simulateWGMoneyBalanceUpdate", 
    "toggleWotPlusDev", 
    "validateCrewAssistOrderSets"
  ], 
  "bases": [
    "skeletons.gui.game_control.IWotPlusController", 
    "gui.game_control.wot_plus_controller._ProBoostMixin", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### gui.game_control.wot_plus_controller.WotPlusController._cancelScheduledInvalidation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController._invalidateCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController._invalidateProBoost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController._invalidateSubscriptionState

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController._notifyClient

- Kind: method
- Signature: (self, lastSeenStatus, currentStatus, notifications)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController._onClientUpdate

- Kind: method
- Signature: (self, diff, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController._onCmdResponseReceived

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController._onConfigModelUpdated

- Kind: method
- Signature: (self, gpKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController._onRenewableSubscriptionStatusChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController._refreshAssistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController._resolveSubscriptionAndSteamState

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController._scheduleInvalidation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.activateProBoostOnCurrentVehicleDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.activateProBoostOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.activateWotPlusDev

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.canBeProBoosted

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.getActiveSubscriptionPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.getBillingPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.getCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.getFormattedDailyAttendanceBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.getGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.getMostPopularOptDevicesLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.getNextBillingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.getOptDeviceAssistPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.getProBoostActivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.getProBoostedVehicleInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.getSRCAssetManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.getServiceRecordBackgroundID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.getServiceRecordRibbonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.getSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.getVehicleIDWithIdleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.giveAttendanceRewardDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.hasCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.hasOptDeviceAssistLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.hasSteamSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.hasSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.hasVehicleCrewIdleXP

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.ifAccount

- Kind: method
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.isCrewAssistEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.isDailyAttendanceQuest

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.isFreeToDemount

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.isSubscriptionBoughtViaPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.isWotPlusVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.onDailyAttendanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.onLobbyStarted

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.refreshProBoostCooldownDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.selectIdleCrewXPVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.setWotPlusStateDev

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.shouldRedirectToSteam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.simulateNewGameDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.simulateWGMoneyBalanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.toggleWotPlusDev

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusController.validateCrewAssistOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller.WotPlusController"
}

### gui.game_control.wot_plus_controller.WotPlusPeriodicityEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "P12MONTHS", 
    "P6MONTHS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.game_control.wot_plus_controller.WotPlusState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ACTIVE", 
    "CANCELLED", 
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

### gui.game_control.wot_plus_controller.WotPlusTier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "CORE", 
    "NONE", 
    "PRO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.wot_plus_controller._ProBoostMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_callOnCooldownIsFinishedEvent", 
    "ifAccount", 
    "isProBoostTimerRunning", 
    "startProBoostTimer", 
    "stopProBoostTimer"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.wot_plus_controller._ProBoostMixin._callOnCooldownIsFinishedEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller._ProBoostMixin"
}

### gui.game_control.wot_plus_controller._ProBoostMixin.ifAccount

- Kind: method
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller._ProBoostMixin"
}

### gui.game_control.wot_plus_controller._ProBoostMixin.isProBoostTimerRunning

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller._ProBoostMixin"
}

### gui.game_control.wot_plus_controller._ProBoostMixin.startProBoostTimer

- Kind: method
- Signature: (self, remainingTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller._ProBoostMixin"
}

### gui.game_control.wot_plus_controller._ProBoostMixin.stopProBoostTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus_controller._ProBoostMixin"
}

### gui.game_control.wot_plus_controller._logger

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

### gui.game_control.wot_plus_controller.condition

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.wot_plus_controller.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.wot_plus_controller.g_currentVehicle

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

### gui.game_control.wot_plus_controller.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### gui.game_control.wot_plus_controller.renewableSubscriptionsConfigSchema

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "renewable_subscription_common.schema._SubscriptionFeaturesSchema"
}

### gui.game_control.wot_plus_controller.synchronizeDicts

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.wot_plus_controller.time

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

time() -> floating point number

Return the current time in seconds since the Epoch.
Fractions of a second may be present if the system clock provides them.

Attributes JSON:
{
  "callable": true
}

### gui.game_control.wot_plus_controller.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.game_control.wot_plus_controller.wg_await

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

- gui.game_control.wot_plus_controller.AWARDS_SIZES — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.wot_plus_controller.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- gui.game_control.wot_plus_controller.CallbackDelayer — DECLARES_METHOD → gui.game_control.wot_plus_controller.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.game_control.wot_plus_controller.CallbackDelayer — DECLARES_METHOD → gui.game_control.wot_plus_controller.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.game_control.wot_plus_controller.CallbackDelayer — DECLARES_METHOD → gui.game_control.wot_plus_controller.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.game_control.wot_plus_controller.CallbackDelayer — DECLARES_METHOD → gui.game_control.wot_plus_controller.CallbackDelayer.destroy (Runtime class dictionary)
- gui.game_control.wot_plus_controller.CallbackDelayer — DECLARES_METHOD → gui.game_control.wot_plus_controller.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.game_control.wot_plus_controller.CallbackDelayer — DECLARES_METHOD → gui.game_control.wot_plus_controller.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.game_control.wot_plus_controller.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.game_control.wot_plus_controller.CurtailingAwardsComposer — DECLARES_METHOD → gui.game_control.wot_plus_controller.CurtailingAwardsComposer._getShortBonusesData (Runtime class dictionary)
- gui.game_control.wot_plus_controller.CurtailingAwardsComposer — DECLARES_METHOD → gui.game_control.wot_plus_controller.CurtailingAwardsComposer._isMergeAllow (Runtime class dictionary)
- gui.game_control.wot_plus_controller.CurtailingAwardsComposer — DECLARES_METHOD → gui.game_control.wot_plus_controller.CurtailingAwardsComposer._packBonus (Runtime class dictionary)
- gui.game_control.wot_plus_controller.CurtailingAwardsComposer — DECLARES_METHOD → gui.game_control.wot_plus_controller.CurtailingAwardsComposer._packBonuses (Runtime class dictionary)
- gui.game_control.wot_plus_controller.CurtailingAwardsComposer — DECLARES_METHOD → gui.game_control.wot_plus_controller.CurtailingAwardsComposer._packMergedBonuses (Runtime class dictionary)
- gui.game_control.wot_plus_controller.CurtailingAwardsComposer — DECLARES_METHOD → gui.game_control.wot_plus_controller.CurtailingAwardsComposer.getShortBonusesData (Runtime class dictionary)
- gui.game_control.wot_plus_controller.CurtailingAwardsComposer — INHERITS → gui.server_events.awards_formatters.QuestsBonusComposer (Runtime class __bases__)
- gui.game_control.wot_plus_controller.Enum — DECLARES_METHOD → gui.game_control.wot_plus_controller.Enum._convert (Runtime class dictionary)
- gui.game_control.wot_plus_controller.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus_controller.Event — DECLARES_METHOD → gui.game_control.wot_plus_controller.Event.clear (Runtime class dictionary)
- gui.game_control.wot_plus_controller.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.game_control.wot_plus_controller.IItemsCache — DECLARES_METHOD → gui.game_control.wot_plus_controller.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IItemsCache — DECLARES_METHOD → gui.game_control.wot_plus_controller.IItemsCache.init (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IItemsCache — DECLARES_METHOD → gui.game_control.wot_plus_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IItemsCache — DECLARES_METHOD → gui.game_control.wot_plus_controller.IItemsCache.update (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IItemsCache — DECLARES_PROPERTY → gui.game_control.wot_plus_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.wot_plus_controller.IItemsCache — DECLARES_PROPERTY → gui.game_control.wot_plus_controller.IItemsCache.items (Runtime property descriptor)
- gui.game_control.wot_plus_controller.IItemsCache — DECLARES_PROPERTY → gui.game_control.wot_plus_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.wot_plus_controller.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.wot_plus_controller.ISteamCompletionController — DECLARES_METHOD → gui.game_control.wot_plus_controller.ISteamCompletionController.setAddEmailOverlayShown (Runtime class dictionary)
- gui.game_control.wot_plus_controller.ISteamCompletionController — DECLARES_METHOD → gui.game_control.wot_plus_controller.ISteamCompletionController.setConfirmEmailOverlayAllowed (Runtime class dictionary)
- gui.game_control.wot_plus_controller.ISteamCompletionController — DECLARES_PROPERTY → gui.game_control.wot_plus_controller.ISteamCompletionController.isAddEmailOverlayShown (Runtime property descriptor)
- gui.game_control.wot_plus_controller.ISteamCompletionController — DECLARES_PROPERTY → gui.game_control.wot_plus_controller.ISteamCompletionController.isConfirmEmailOverlayAllowed (Runtime property descriptor)
- gui.game_control.wot_plus_controller.ISteamCompletionController — DECLARES_PROPERTY → gui.game_control.wot_plus_controller.ISteamCompletionController.isLockNotificationManagerNeeded (Runtime property descriptor)
- gui.game_control.wot_plus_controller.ISteamCompletionController — DECLARES_PROPERTY → gui.game_control.wot_plus_controller.ISteamCompletionController.isSteamAccount (Runtime property descriptor)
- gui.game_control.wot_plus_controller.ISteamCompletionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.wot_plus_controller.ISystemMessages — DECLARES_METHOD → gui.game_control.wot_plus_controller.ISystemMessages.destroy (Runtime class dictionary)
- gui.game_control.wot_plus_controller.ISystemMessages — DECLARES_METHOD → gui.game_control.wot_plus_controller.ISystemMessages.init (Runtime class dictionary)
- gui.game_control.wot_plus_controller.ISystemMessages — DECLARES_METHOD → gui.game_control.wot_plus_controller.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- gui.game_control.wot_plus_controller.ISystemMessages — DECLARES_METHOD → gui.game_control.wot_plus_controller.ISystemMessages.pushMessage (Runtime class dictionary)
- gui.game_control.wot_plus_controller.ISystemMessages — DECLARES_PROPERTY → gui.game_control.wot_plus_controller.ISystemMessages.proto (Runtime property descriptor)
- gui.game_control.wot_plus_controller.ISystemMessages — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus_controller.IUserSubscriptionsFetchController — INHERITS → skeletons.gui.platform.controller.IPlatformRequestController (Runtime class __bases__)
- gui.game_control.wot_plus_controller.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.IWotPlusController.getState (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.IWotPlusController.getTier (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.game_control.wot_plus_controller.IWotPlusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.wot_plus_controller.NotificationTypeTemplate — DECLARES_PROPERTY → gui.game_control.wot_plus_controller.NotificationTypeTemplate.getDisable (Runtime property descriptor)
- gui.game_control.wot_plus_controller.NotificationTypeTemplate — DECLARES_PROPERTY → gui.game_control.wot_plus_controller.NotificationTypeTemplate.getEnable (Runtime property descriptor)
- gui.game_control.wot_plus_controller.NotificationTypeTemplate — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.wot_plus_controller.RENEWABLE_SUBSCRIPTION_ENTITLEMENTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus_controller.REQ_CRITERIA — DECLARES_METHOD → gui.game_control.wot_plus_controller.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.game_control.wot_plus_controller.REQ_CRITERIA — DECLARES_METHOD → gui.game_control.wot_plus_controller.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.game_control.wot_plus_controller.REQ_CRITERIA — DECLARES_METHOD → gui.game_control.wot_plus_controller.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.game_control.wot_plus_controller.REQ_CRITERIA — DECLARES_METHOD → gui.game_control.wot_plus_controller.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.game_control.wot_plus_controller.REQ_CRITERIA — DECLARES_METHOD → gui.game_control.wot_plus_controller.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.game_control.wot_plus_controller.REQ_CRITERIA — DECLARES_METHOD → gui.game_control.wot_plus_controller.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.game_control.wot_plus_controller.REQ_CRITERIA — DECLARES_METHOD → gui.game_control.wot_plus_controller.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.game_control.wot_plus_controller.REQ_CRITERIA — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus_controller.SCH_CLIENT_MSG_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus_controller.ServiceRecordAssetManager — DECLARES_METHOD → gui.game_control.wot_plus_controller.ServiceRecordAssetManager._onSyncFinished (Runtime class dictionary)
- gui.game_control.wot_plus_controller.ServiceRecordAssetManager — DECLARES_METHOD → gui.game_control.wot_plus_controller.ServiceRecordAssetManager.clear (Runtime class dictionary)
- gui.game_control.wot_plus_controller.ServiceRecordAssetManager — DECLARES_METHOD → gui.game_control.wot_plus_controller.ServiceRecordAssetManager.getBackground (Runtime class dictionary)
- gui.game_control.wot_plus_controller.ServiceRecordAssetManager — DECLARES_METHOD → gui.game_control.wot_plus_controller.ServiceRecordAssetManager.getDownloadedBackgroundIDs (Runtime class dictionary)
- gui.game_control.wot_plus_controller.ServiceRecordAssetManager — DECLARES_METHOD → gui.game_control.wot_plus_controller.ServiceRecordAssetManager.getDownloadedBackgrounds (Runtime class dictionary)
- gui.game_control.wot_plus_controller.ServiceRecordAssetManager — DECLARES_METHOD → gui.game_control.wot_plus_controller.ServiceRecordAssetManager.getDownloadedRibbonIDs (Runtime class dictionary)
- gui.game_control.wot_plus_controller.ServiceRecordAssetManager — DECLARES_METHOD → gui.game_control.wot_plus_controller.ServiceRecordAssetManager.getDownloadedRibbons (Runtime class dictionary)
- gui.game_control.wot_plus_controller.ServiceRecordAssetManager — DECLARES_METHOD → gui.game_control.wot_plus_controller.ServiceRecordAssetManager.getRibbon (Runtime class dictionary)
- gui.game_control.wot_plus_controller.ServiceRecordAssetManager — DECLARES_METHOD → gui.game_control.wot_plus_controller.ServiceRecordAssetManager.init (Runtime class dictionary)
- gui.game_control.wot_plus_controller.ServiceRecordAssetManager — DECLARES_METHOD → gui.game_control.wot_plus_controller.ServiceRecordAssetManager.isSyncing (Runtime class dictionary)
- gui.game_control.wot_plus_controller.ServiceRecordAssetManager — DECLARES_METHOD → gui.game_control.wot_plus_controller.ServiceRecordAssetManager.isUsingOfflineMode (Runtime class dictionary)
- gui.game_control.wot_plus_controller.ServiceRecordAssetManager — DECLARES_METHOD → gui.game_control.wot_plus_controller.ServiceRecordAssetManager.sync (Runtime class dictionary)
- gui.game_control.wot_plus_controller.ServiceRecordAssetManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus_controller.SimpleBonus — DECLARES_METHOD → gui.game_control.wot_plus_controller.SimpleBonus._SimpleBonus__getCommonAwardsVOs (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus — DECLARES_METHOD → gui.game_control.wot_plus_controller.SimpleBonus._format (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus — DECLARES_METHOD → gui.game_control.wot_plus_controller.SimpleBonus._getWrappedBonusList (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus — DECLARES_METHOD → gui.game_control.wot_plus_controller.SimpleBonus.carouselFormat (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus — DECLARES_METHOD → gui.game_control.wot_plus_controller.SimpleBonus.format (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus — DECLARES_METHOD → gui.game_control.wot_plus_controller.SimpleBonus.formatValue (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus — DECLARES_METHOD → gui.game_control.wot_plus_controller.SimpleBonus.formattedList (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus — DECLARES_METHOD → gui.game_control.wot_plus_controller.SimpleBonus.getCompensationReason (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus — DECLARES_METHOD → gui.game_control.wot_plus_controller.SimpleBonus.getContext (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus — DECLARES_METHOD → gui.game_control.wot_plus_controller.SimpleBonus.getDescription (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus — DECLARES_METHOD → gui.game_control.wot_plus_controller.SimpleBonus.getIcon (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus — DECLARES_METHOD → gui.game_control.wot_plus_controller.SimpleBonus.getIconBySize (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus — DECLARES_METHOD → gui.game_control.wot_plus_controller.SimpleBonus.getIconLabel (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus — DECLARES_METHOD → gui.game_control.wot_plus_controller.SimpleBonus.getIconResource (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus — DECLARES_METHOD → gui.game_control.wot_plus_controller.SimpleBonus.getLightViewModelData (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus — DECLARES_METHOD → gui.game_control.wot_plus_controller.SimpleBonus.getList (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus — DECLARES_METHOD → gui.game_control.wot_plus_controller.SimpleBonus.getName (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus — DECLARES_METHOD → gui.game_control.wot_plus_controller.SimpleBonus.getTooltip (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus — DECLARES_METHOD → gui.game_control.wot_plus_controller.SimpleBonus.getTooltipData (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus — DECLARES_METHOD → gui.game_control.wot_plus_controller.SimpleBonus.getTooltipIcon (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus — DECLARES_METHOD → gui.game_control.wot_plus_controller.SimpleBonus.getValue (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus — DECLARES_METHOD → gui.game_control.wot_plus_controller.SimpleBonus.getWrappedEpicBonusList (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus — DECLARES_METHOD → gui.game_control.wot_plus_controller.SimpleBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus — DECLARES_METHOD → gui.game_control.wot_plus_controller.SimpleBonus.hasIconFormat (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus — DECLARES_METHOD → gui.game_control.wot_plus_controller.SimpleBonus.isCompensation (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus — DECLARES_METHOD → gui.game_control.wot_plus_controller.SimpleBonus.isEqual (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus — DECLARES_METHOD → gui.game_control.wot_plus_controller.SimpleBonus.isShowInGUI (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus — DECLARES_METHOD → gui.game_control.wot_plus_controller.SimpleBonus.setValue (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus — DECLARES_METHOD → gui.game_control.wot_plus_controller.SimpleBonus.updateContext (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus — DECLARES_METHOD → gui.game_control.wot_plus_controller.SimpleBonus.wrapToItemsPack (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SimpleBonus — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus_controller.SubscriptionRequestPlatform — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage._getCurrentTierSettings (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage._getEnabledTierSettings (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage._getFeatureAvailability (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage._getSpecificTierSettings (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getAdditionalXPBonusConfig (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getAdditionalXPBonusCount (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getAllProductCodes (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getBadgesConfig (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getBattleBonusesFeatureFactors (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getBattlePassVehiclePointsListForMode (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getBestBattlePassBonusTier (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getCrewXPPerMinute (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getDailyAttendanceQuestPrefix (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getDefCrewXPPerMinute (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getEnabledBadges (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getExcludedMapsCount (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getExclusiveVehicleConfig (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getExclusiveVehicles (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getExclusiveVehiclesCount (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getGoldReserveGain (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getMaxGoldReserveCapacity (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getProBoostApplicableVehiclesLimit (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getProBoostBonusFactors (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getProBoostCompatibleVehicles (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getProBoostCooldown (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getProBoostExcludedTags (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getProductCodesForTier (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.getTierAvailableFeatures (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.hasVehicleProBoostExcludedTags (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isAdditionalXPBonusAvailable (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isAdditionalXPBonusEnabled (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isBadgesAvailable (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isBadgesEnabled (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isBattleBonusesAvailable (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isBattleBonusesEnabled (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isBattlePassBonusIncludedInAnyTier (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isBattlePassFeatureAvailable (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isBattlePassFeatureEnabled (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isCrewAssistantAvailable (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isCrewAssistantEnabled (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isDailyAttendanceFeatureAvailable (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isDailyAttendanceFeatureEnabled (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isEnabledForSteam (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isExcludedMapFeatureAvailable (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isExcludedMapFeatureEnabled (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isExclusiveVehicleAvailable (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isExclusiveVehicleEnabled (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isFreeDeluxeEquipmentDemountingAvailable (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isFreeDeluxeEquipmentDemountingEnabled (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isFreeEquipmentDemountingAvailable (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isFreeEquipmentDemountingEnabled (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isGoldReserveFeatureAvailable (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isGoldReserveFeatureEnabled (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isOptionalDevicesAssistantAvailable (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isOptionalDevicesAssistantEnabled (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isPassiveCrewXPAvailable (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isPassiveCrewXPEnabled (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isProBoostFeatureAvailable (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isProBoostFeatureEnabled (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isProductEnabledForSteam (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isRenewableSubscriptionEnabled (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isServiceRecordCustomizationAvailable (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isServiceRecordCustomizationEnabled (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.isVehicleProBoostCompatible (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.iterTier (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.reverseIterTiers (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — DECLARES_METHOD → gui.game_control.wot_plus_controller.SubscriptionSettingsStorage.updateTierID (Runtime class dictionary)
- gui.game_control.wot_plus_controller.SubscriptionSettingsStorage — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus_controller.SubscriptionStatus — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.wot_plus_controller.UserSubscription — DECLARES_METHOD → gui.game_control.wot_plus_controller.UserSubscription.loadFromData (Runtime class dictionary)
- gui.game_control.wot_plus_controller.UserSubscription — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus_controller.WotPlusAssistant — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusAssistant._fetchLoadouts (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusAssistant — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusAssistant.addLoadoutType (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusAssistant — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusAssistant.clear (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusAssistant — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusAssistant.clearWithCacheDelete (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusAssistant — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusAssistant.destroy (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusAssistant — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusAssistant.heatCache (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusAssistant — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusAssistant.start (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusAssistant — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusAssistant.subscriptionValidated (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusAssistant — DECLARES_PROPERTY → gui.game_control.wot_plus_controller.WotPlusAssistant.crewAssistant (Runtime property descriptor)
- gui.game_control.wot_plus_controller.WotPlusAssistant — DECLARES_PROPERTY → gui.game_control.wot_plus_controller.WotPlusAssistant.optDeviceAssistant (Runtime property descriptor)
- gui.game_control.wot_plus_controller.WotPlusAssistant — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController._cancelScheduledInvalidation (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController._invalidateCallback (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController._invalidateProBoost (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController._invalidateSubscriptionState (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController._notifyClient (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController._onClientUpdate (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController._onCmdResponseReceived (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController._onConfigModelUpdated (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController._onRenewableSubscriptionStatusChanged (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController._refreshAssistance (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController._resolveSubscriptionAndSteamState (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController._scheduleInvalidation (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.activateProBoostOnCurrentVehicleDev (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.fini (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.getExpiryTime (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.getGoldReserve (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.getStartTime (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.getState (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.getTier (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.giveAttendanceRewardDev (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.hasSubscription (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.ifAccount (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.init (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.onDisconnected (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.onLobbyStarted (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.refreshProBoostCooldownDev (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.setWotPlusStateDev (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.shouldRedirectToSteam (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — DECLARES_METHOD → gui.game_control.wot_plus_controller.WotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.game_control.wot_plus_controller.WotPlusController — INHERITS → gui.game_control.wot_plus_controller._ProBoostMixin (Runtime class __bases__)
- gui.game_control.wot_plus_controller.WotPlusController — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.game_control.wot_plus_controller.WotPlusController — INHERITS → skeletons.gui.game_control.IWotPlusController (Runtime class __bases__)
- gui.game_control.wot_plus_controller.WotPlusPeriodicityEnum — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.game_control.wot_plus_controller.WotPlusState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.game_control.wot_plus_controller.WotPlusTier — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus_controller._ProBoostMixin — DECLARES_METHOD → gui.game_control.wot_plus_controller._ProBoostMixin._callOnCooldownIsFinishedEvent (Runtime class dictionary)
- gui.game_control.wot_plus_controller._ProBoostMixin — DECLARES_METHOD → gui.game_control.wot_plus_controller._ProBoostMixin.ifAccount (Runtime class dictionary)
- gui.game_control.wot_plus_controller._ProBoostMixin — DECLARES_METHOD → gui.game_control.wot_plus_controller._ProBoostMixin.isProBoostTimerRunning (Runtime class dictionary)
- gui.game_control.wot_plus_controller._ProBoostMixin — DECLARES_METHOD → gui.game_control.wot_plus_controller._ProBoostMixin.startProBoostTimer (Runtime class dictionary)
- gui.game_control.wot_plus_controller._ProBoostMixin — DECLARES_METHOD → gui.game_control.wot_plus_controller._ProBoostMixin.stopProBoostTimer (Runtime class dictionary)
- gui.game_control.wot_plus_controller._ProBoostMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.wot_plus_controller — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.game_control.wot_plus_controller — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.game_control.wot_plus_controller — EXPOSES_RUNTIME_INSTANCE → renewable_subscription_common.schema._SubscriptionFeaturesSchema (Instance found in module global namespace)
- gui.game_control.wot_plus_controller — IMPORTS → AccountCommands (Runtime module namespace reference)
- gui.game_control.wot_plus_controller — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.game_control.wot_plus_controller — IMPORTS → constants (Runtime module namespace reference)
- gui.game_control.wot_plus_controller — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui.game_control.wot_plus_controller — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.game_control.wot_plus_controller — IMPORTS → gui.server_events.settings (Runtime module namespace reference)
- gui.game_control.wot_plus_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.game_control.wot_plus_controller — IMPORTS → logging (Runtime module namespace reference)
- gui.game_control.wot_plus_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:45:58Z | runtime_introspection | Read-only REPL inventory: 322 symbols and 312 relationships.
