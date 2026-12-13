# uilogging.wot_plus.loggers runtime API

- Module: uilogging.wot_plus.loggers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:15Z
- Symbols: 104
- Resources: 0

## Runtime symbols

### uilogging.wot_plus.loggers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "AccountDashboardFeature", 
    "BONUS_NAME_TO_ITEM_MAP", 
    "Enum", 
    "FEATURE", 
    "IItemsCache", 
    "IWotPlusController", 
    "MIN_VIEW_TIME", 
    "MetricsLogger", 
    "PREMIUM_TYPE", 
    "PremiumAccountStateStr", 
    "RewardScreenTooltips", 
    "SubscriptionStateMixinKeys", 
    "SubscriptionsStateMixin", 
    "TYPE_CHECKING", 
    "WOT_PLUS_STATE_TO_LOG_STATE_MAP", 
    "WoTPlusBonusType", 
    "WotPlusAccountDashboardLogger", 
    "WotPlusAccountDashboardWidgetLogger", 
    "WotPlusEventLogger", 
    "WotPlusHeaderLogger", 
    "WotPlusHeaderTooltipLogger", 
    "WotPlusInfoPageLogger", 
    "WotPlusKeys", 
    "WotPlusLogActions", 
    "WotPlusReservesLogger", 
    "WotPlusRewardScreenLogger", 
    "WotPlusRewardTooltipLogger", 
    "WotPlusState", 
    "WotPlusStateStr", 
    "WotPlusSubscriptionViewLogger", 
    "WotPlusViewCloseLogger", 
    "WotPlusViewLogger", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging", 
    "noexcept"
  ]
}

### uilogging.wot_plus.loggers.AccountDashboardFeature

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "EXCLUDED_MAPS_WIDGET", 
    "RESERVE_WIDGET", 
    "SUBSCRIPTION_WIDGET", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.wot_plus.loggers.Enum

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

### uilogging.wot_plus.loggers.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.Enum"
}

### uilogging.wot_plus.loggers.FEATURE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### uilogging.wot_plus.loggers.IItemsCache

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

### uilogging.wot_plus.loggers.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.wot_plus.loggers.IItemsCache"
}

### uilogging.wot_plus.loggers.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.IItemsCache"
}

### uilogging.wot_plus.loggers.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.IItemsCache"
}

### uilogging.wot_plus.loggers.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.wot_plus.loggers.IItemsCache"
}

### uilogging.wot_plus.loggers.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.IItemsCache"
}

### uilogging.wot_plus.loggers.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.IItemsCache"
}

### uilogging.wot_plus.loggers.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "uilogging.wot_plus.loggers.IItemsCache"
}

### uilogging.wot_plus.loggers.IWotPlusController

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

### uilogging.wot_plus.loggers.IWotPlusController.activateProBoostOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

### uilogging.wot_plus.loggers.IWotPlusController.activateWotPlusDev

- Kind: method
- Signature: (self, expirySecondsInFuture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

### uilogging.wot_plus.loggers.IWotPlusController.canBeProBoosted

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

### uilogging.wot_plus.loggers.IWotPlusController.getActiveSubscriptionPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

### uilogging.wot_plus.loggers.IWotPlusController.getBillingPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

### uilogging.wot_plus.loggers.IWotPlusController.getCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

### uilogging.wot_plus.loggers.IWotPlusController.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

### uilogging.wot_plus.loggers.IWotPlusController.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

### uilogging.wot_plus.loggers.IWotPlusController.getFormattedDailyAttendanceBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

### uilogging.wot_plus.loggers.IWotPlusController.getGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

### uilogging.wot_plus.loggers.IWotPlusController.getMostPopularOptDevicesLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

### uilogging.wot_plus.loggers.IWotPlusController.getNextBillingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

### uilogging.wot_plus.loggers.IWotPlusController.getOptDeviceAssistPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

### uilogging.wot_plus.loggers.IWotPlusController.getProBoostActivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

### uilogging.wot_plus.loggers.IWotPlusController.getProBoostedVehicleInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

### uilogging.wot_plus.loggers.IWotPlusController.getSRCAssetManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

### uilogging.wot_plus.loggers.IWotPlusController.getServiceRecordBackgroundID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

### uilogging.wot_plus.loggers.IWotPlusController.getServiceRecordRibbonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

### uilogging.wot_plus.loggers.IWotPlusController.getSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

### uilogging.wot_plus.loggers.IWotPlusController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

### uilogging.wot_plus.loggers.IWotPlusController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

### uilogging.wot_plus.loggers.IWotPlusController.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

### uilogging.wot_plus.loggers.IWotPlusController.getVehicleIDWithIdleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

### uilogging.wot_plus.loggers.IWotPlusController.hasCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

### uilogging.wot_plus.loggers.IWotPlusController.hasOptDeviceAssistLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

### uilogging.wot_plus.loggers.IWotPlusController.hasSteamSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

### uilogging.wot_plus.loggers.IWotPlusController.hasSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

### uilogging.wot_plus.loggers.IWotPlusController.hasVehicleCrewIdleXP

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

### uilogging.wot_plus.loggers.IWotPlusController.isCrewAssistEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

### uilogging.wot_plus.loggers.IWotPlusController.isDailyAttendanceQuest

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

### uilogging.wot_plus.loggers.IWotPlusController.isFreeToDemount

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

### uilogging.wot_plus.loggers.IWotPlusController.isSubscriptionBoughtViaPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

### uilogging.wot_plus.loggers.IWotPlusController.isWotPlusVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

### uilogging.wot_plus.loggers.IWotPlusController.onDailyAttendanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

### uilogging.wot_plus.loggers.IWotPlusController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

### uilogging.wot_plus.loggers.IWotPlusController.selectIdleCrewXPVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

### uilogging.wot_plus.loggers.IWotPlusController.simulateNewGameDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

### uilogging.wot_plus.loggers.IWotPlusController.simulateWGMoneyBalanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

### uilogging.wot_plus.loggers.IWotPlusController.toggleWotPlusDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

### uilogging.wot_plus.loggers.IWotPlusController.validateCrewAssistOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.IWotPlusController"
}

### uilogging.wot_plus.loggers.MIN_VIEW_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### uilogging.wot_plus.loggers.MetricsLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "log", 
    "logOnce", 
    "stopAction"
  ], 
  "bases": [
    "uilogging.base.logger._BaseLogger"
  ]
}

### uilogging.wot_plus.loggers.MetricsLogger.log

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.MetricsLogger"
}

### uilogging.wot_plus.loggers.MetricsLogger.logOnce

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.MetricsLogger"
}

### uilogging.wot_plus.loggers.MetricsLogger.stopAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.MetricsLogger"
}

### uilogging.wot_plus.loggers.PREMIUM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "AFFECTING_TYPES", 
    "AFFECTING_TYPES_SET", 
    "ANY", 
    "BASIC", 
    "NONE", 
    "PLUS", 
    "TYPES_SORTED", 
    "VIP", 
    "activePremium", 
    "initialData"
  ], 
  "bases": []
}

### uilogging.wot_plus.loggers.PREMIUM_TYPE.activePremium

- Kind: method
- Signature: (cls, premMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.PREMIUM_TYPE"
}

### uilogging.wot_plus.loggers.PREMIUM_TYPE.initialData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.PREMIUM_TYPE"
}

### uilogging.wot_plus.loggers.PremiumAccountStateStr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ACTIVE", 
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

### uilogging.wot_plus.loggers.RewardScreenTooltips

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ATTENDANCE_REWARD", 
    "EXCLUDED_MAP", 
    "EXCLUSIVE_VEHICLE", 
    "FREE_EQUIPMENT_MOVEMENT", 
    "GOLD_RESERVE", 
    "PASSIVE_CREW_XP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.wot_plus.loggers.SubscriptionStateMixinKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "PREMIUM", 
    "WOT_PLUS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.wot_plus.loggers.SubscriptionsStateMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_formatState", 
    "_getPremiumAccountStateSerialized", 
    "_getWotPlusStateSerialized", 
    "_itemsCache", 
    "_wotPlusCtrl", 
    "getSubscriptionsStatesSerialized"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### uilogging.wot_plus.loggers.SubscriptionsStateMixin._formatState

- Kind: method
- Signature: (key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.SubscriptionsStateMixin"
}

### uilogging.wot_plus.loggers.SubscriptionsStateMixin._getPremiumAccountStateSerialized

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.SubscriptionsStateMixin"
}

### uilogging.wot_plus.loggers.SubscriptionsStateMixin._getWotPlusStateSerialized

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.SubscriptionsStateMixin"
}

### uilogging.wot_plus.loggers.SubscriptionsStateMixin.getSubscriptionsStatesSerialized

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.SubscriptionsStateMixin"
}

### uilogging.wot_plus.loggers.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### uilogging.wot_plus.loggers.WoTPlusBonusType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ADDITIONAL_BONUSES", 
    "ATTENDANCE_REWARD", 
    "BADGES", 
    "BATTLE_BONUSES", 
    "BATTLE_PASS_PLUS", 
    "EXCLUDED_MAP", 
    "EXCLUSIVE_VEHICLE", 
    "FREE_EQUIPMENT_DEMOUNTING", 
    "GOLD_BANK", 
    "IDLE_CREW_XP", 
    "OPTIONAL_DEVICES_ASSISTANT", 
    "PRO_BOOST", 
    "SERVICE_RECORD_CUSTOMIZATION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### uilogging.wot_plus.loggers.WotPlusAccountDashboardLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onViewFinalize"
  ], 
  "bases": [
    "uilogging.wot_plus.loggers.WotPlusViewCloseLogger", 
    "uilogging.wot_plus.loggers.SubscriptionsStateMixin"
  ]
}

### uilogging.wot_plus.loggers.WotPlusAccountDashboardLogger.onViewFinalize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.WotPlusAccountDashboardLogger"
}

### uilogging.wot_plus.loggers.WotPlusAccountDashboardWidgetLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "logWidgetClickEvent"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger", 
    "uilogging.wot_plus.loggers.SubscriptionsStateMixin"
  ]
}

### uilogging.wot_plus.loggers.WotPlusAccountDashboardWidgetLogger.logWidgetClickEvent

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.WotPlusAccountDashboardWidgetLogger"
}

### uilogging.wot_plus.loggers.WotPlusEventLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_eventParent", 
    "logClickEvent", 
    "logCloseEvent"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

### uilogging.wot_plus.loggers.WotPlusEventLogger.logClickEvent

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.WotPlusEventLogger"
}

### uilogging.wot_plus.loggers.WotPlusEventLogger.logCloseEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.WotPlusEventLogger"
}

### uilogging.wot_plus.loggers.WotPlusHeaderLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "logClickEvent"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

### uilogging.wot_plus.loggers.WotPlusHeaderLogger.logClickEvent

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.WotPlusHeaderLogger"
}

### uilogging.wot_plus.loggers.WotPlusHeaderTooltipLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "onViewFinalize"
  ], 
  "bases": [
    "uilogging.wot_plus.loggers.WotPlusViewLogger"
  ]
}

### uilogging.wot_plus.loggers.WotPlusHeaderTooltipLogger.onViewFinalize

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.WotPlusHeaderTooltipLogger"
}

### uilogging.wot_plus.loggers.WotPlusInfoPageLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "logInfoPage"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger", 
    "uilogging.wot_plus.loggers.SubscriptionsStateMixin"
  ]
}

### uilogging.wot_plus.loggers.WotPlusInfoPageLogger.logInfoPage

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.WotPlusInfoPageLogger"
}

### uilogging.wot_plus.loggers.WotPlusKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ACCOUNT_DASHBOARD", 
    "CLOSE_BUTTON", 
    "DETAILS_BUTTON", 
    "HANGAR", 
    "HEADER_TOOLTIP", 
    "INFO_BUTTON", 
    "RESERVE_AWARD_VIEW", 
    "RESERVE_VIEW", 
    "REWARD_SCREEN", 
    "SUBSCRIPTION_PAGE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.wot_plus.loggers.WotPlusLogActions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "CLICK", 
    "CLOSE", 
    "VIEWED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.wot_plus.loggers.WotPlusReservesLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "logClickEvent", 
    "onViewFinalize"
  ], 
  "bases": [
    "uilogging.wot_plus.loggers.WotPlusViewCloseLogger", 
    "uilogging.wot_plus.loggers.SubscriptionsStateMixin"
  ]
}

### uilogging.wot_plus.loggers.WotPlusReservesLogger.logClickEvent

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.WotPlusReservesLogger"
}

### uilogging.wot_plus.loggers.WotPlusReservesLogger.onViewFinalize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.WotPlusReservesLogger"
}

### uilogging.wot_plus.loggers.WotPlusRewardScreenLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "uilogging.wot_plus.loggers.WotPlusViewCloseLogger"
  ]
}

### uilogging.wot_plus.loggers.WotPlusRewardTooltipLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "uilogging.wot_plus.loggers.WotPlusViewLogger"
  ]
}

### uilogging.wot_plus.loggers.WotPlusState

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

### uilogging.wot_plus.loggers.WotPlusStateStr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ACTIVE", 
    "INACTIVE", 
    "SUSPENDED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### uilogging.wot_plus.loggers.WotPlusSubscriptionViewLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "logClickEvent", 
    "onViewFinalize"
  ], 
  "bases": [
    "uilogging.wot_plus.loggers.WotPlusViewCloseLogger", 
    "uilogging.wot_plus.loggers.SubscriptionsStateMixin"
  ]
}

### uilogging.wot_plus.loggers.WotPlusSubscriptionViewLogger.logClickEvent

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.WotPlusSubscriptionViewLogger"
}

### uilogging.wot_plus.loggers.WotPlusSubscriptionViewLogger.onViewFinalize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.WotPlusSubscriptionViewLogger"
}

### uilogging.wot_plus.loggers.WotPlusViewCloseLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "logCloseEvent"
  ], 
  "bases": [
    "uilogging.wot_plus.loggers.WotPlusViewLogger"
  ]
}

### uilogging.wot_plus.loggers.WotPlusViewCloseLogger.logCloseEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.WotPlusViewCloseLogger"
}

### uilogging.wot_plus.loggers.WotPlusViewLogger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_item", 
    "_viewParent", 
    "onViewFinalize", 
    "onViewInitialize"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

### uilogging.wot_plus.loggers.WotPlusViewLogger.onViewFinalize

- Kind: method
- Signature: (*args, **kwArgs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.WotPlusViewLogger"
}

### uilogging.wot_plus.loggers.WotPlusViewLogger.onViewInitialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "uilogging.wot_plus.loggers.WotPlusViewLogger"
}

### uilogging.wot_plus.loggers._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### uilogging.wot_plus.loggers.noexcept

- Kind: function
- Signature: (func)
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

- uilogging.wot_plus.loggers.AccountDashboardFeature — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.wot_plus.loggers.Enum — DECLARES_METHOD → uilogging.wot_plus.loggers.Enum._convert (Runtime class dictionary)
- uilogging.wot_plus.loggers.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.wot_plus.loggers.IItemsCache — DECLARES_METHOD → uilogging.wot_plus.loggers.IItemsCache.fini (Runtime class dictionary)
- uilogging.wot_plus.loggers.IItemsCache — DECLARES_METHOD → uilogging.wot_plus.loggers.IItemsCache.init (Runtime class dictionary)
- uilogging.wot_plus.loggers.IItemsCache — DECLARES_METHOD → uilogging.wot_plus.loggers.IItemsCache.onDisconnected (Runtime class dictionary)
- uilogging.wot_plus.loggers.IItemsCache — DECLARES_METHOD → uilogging.wot_plus.loggers.IItemsCache.update (Runtime class dictionary)
- uilogging.wot_plus.loggers.IItemsCache — DECLARES_PROPERTY → uilogging.wot_plus.loggers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- uilogging.wot_plus.loggers.IItemsCache — DECLARES_PROPERTY → uilogging.wot_plus.loggers.IItemsCache.items (Runtime property descriptor)
- uilogging.wot_plus.loggers.IItemsCache — DECLARES_PROPERTY → uilogging.wot_plus.loggers.IItemsCache.waitForSync (Runtime property descriptor)
- uilogging.wot_plus.loggers.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- uilogging.wot_plus.loggers.IWotPlusController — DECLARES_METHOD → uilogging.wot_plus.loggers.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController — DECLARES_METHOD → uilogging.wot_plus.loggers.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController — DECLARES_METHOD → uilogging.wot_plus.loggers.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController — DECLARES_METHOD → uilogging.wot_plus.loggers.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController — DECLARES_METHOD → uilogging.wot_plus.loggers.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController — DECLARES_METHOD → uilogging.wot_plus.loggers.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController — DECLARES_METHOD → uilogging.wot_plus.loggers.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController — DECLARES_METHOD → uilogging.wot_plus.loggers.IWotPlusController.getExpiryTime (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController — DECLARES_METHOD → uilogging.wot_plus.loggers.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController — DECLARES_METHOD → uilogging.wot_plus.loggers.IWotPlusController.getGoldReserve (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController — DECLARES_METHOD → uilogging.wot_plus.loggers.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController — DECLARES_METHOD → uilogging.wot_plus.loggers.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController — DECLARES_METHOD → uilogging.wot_plus.loggers.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController — DECLARES_METHOD → uilogging.wot_plus.loggers.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController — DECLARES_METHOD → uilogging.wot_plus.loggers.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController — DECLARES_METHOD → uilogging.wot_plus.loggers.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController — DECLARES_METHOD → uilogging.wot_plus.loggers.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController — DECLARES_METHOD → uilogging.wot_plus.loggers.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController — DECLARES_METHOD → uilogging.wot_plus.loggers.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController — DECLARES_METHOD → uilogging.wot_plus.loggers.IWotPlusController.getStartTime (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController — DECLARES_METHOD → uilogging.wot_plus.loggers.IWotPlusController.getState (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController — DECLARES_METHOD → uilogging.wot_plus.loggers.IWotPlusController.getTier (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController — DECLARES_METHOD → uilogging.wot_plus.loggers.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController — DECLARES_METHOD → uilogging.wot_plus.loggers.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController — DECLARES_METHOD → uilogging.wot_plus.loggers.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController — DECLARES_METHOD → uilogging.wot_plus.loggers.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController — DECLARES_METHOD → uilogging.wot_plus.loggers.IWotPlusController.hasSubscription (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController — DECLARES_METHOD → uilogging.wot_plus.loggers.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController — DECLARES_METHOD → uilogging.wot_plus.loggers.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController — DECLARES_METHOD → uilogging.wot_plus.loggers.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController — DECLARES_METHOD → uilogging.wot_plus.loggers.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController — DECLARES_METHOD → uilogging.wot_plus.loggers.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController — DECLARES_METHOD → uilogging.wot_plus.loggers.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController — DECLARES_METHOD → uilogging.wot_plus.loggers.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController — DECLARES_METHOD → uilogging.wot_plus.loggers.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController — DECLARES_METHOD → uilogging.wot_plus.loggers.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController — DECLARES_METHOD → uilogging.wot_plus.loggers.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController — DECLARES_METHOD → uilogging.wot_plus.loggers.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController — DECLARES_METHOD → uilogging.wot_plus.loggers.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController — DECLARES_METHOD → uilogging.wot_plus.loggers.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- uilogging.wot_plus.loggers.IWotPlusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- uilogging.wot_plus.loggers.MetricsLogger — DECLARES_METHOD → uilogging.wot_plus.loggers.MetricsLogger.log (Runtime class dictionary)
- uilogging.wot_plus.loggers.MetricsLogger — DECLARES_METHOD → uilogging.wot_plus.loggers.MetricsLogger.logOnce (Runtime class dictionary)
- uilogging.wot_plus.loggers.MetricsLogger — DECLARES_METHOD → uilogging.wot_plus.loggers.MetricsLogger.stopAction (Runtime class dictionary)
- uilogging.wot_plus.loggers.MetricsLogger — INHERITS → uilogging.base.logger._BaseLogger (Runtime class __bases__)
- uilogging.wot_plus.loggers.PREMIUM_TYPE — DECLARES_METHOD → uilogging.wot_plus.loggers.PREMIUM_TYPE.activePremium (Runtime class dictionary)
- uilogging.wot_plus.loggers.PREMIUM_TYPE — DECLARES_METHOD → uilogging.wot_plus.loggers.PREMIUM_TYPE.initialData (Runtime class dictionary)
- uilogging.wot_plus.loggers.PremiumAccountStateStr — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.wot_plus.loggers.RewardScreenTooltips — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.wot_plus.loggers.SubscriptionStateMixinKeys — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.wot_plus.loggers.SubscriptionsStateMixin — DECLARES_METHOD → uilogging.wot_plus.loggers.SubscriptionsStateMixin._formatState (Runtime class dictionary)
- uilogging.wot_plus.loggers.SubscriptionsStateMixin — DECLARES_METHOD → uilogging.wot_plus.loggers.SubscriptionsStateMixin._getPremiumAccountStateSerialized (Runtime class dictionary)
- uilogging.wot_plus.loggers.SubscriptionsStateMixin — DECLARES_METHOD → uilogging.wot_plus.loggers.SubscriptionsStateMixin._getWotPlusStateSerialized (Runtime class dictionary)
- uilogging.wot_plus.loggers.SubscriptionsStateMixin — DECLARES_METHOD → uilogging.wot_plus.loggers.SubscriptionsStateMixin.getSubscriptionsStatesSerialized (Runtime class dictionary)
- uilogging.wot_plus.loggers.SubscriptionsStateMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.wot_plus.loggers.WoTPlusBonusType — INHERITS → __builtin__.object (Runtime class __bases__)
- uilogging.wot_plus.loggers.WotPlusAccountDashboardLogger — DECLARES_METHOD → uilogging.wot_plus.loggers.WotPlusAccountDashboardLogger.onViewFinalize (Runtime class dictionary)
- uilogging.wot_plus.loggers.WotPlusAccountDashboardLogger — INHERITS → uilogging.wot_plus.loggers.SubscriptionsStateMixin (Runtime class __bases__)
- uilogging.wot_plus.loggers.WotPlusAccountDashboardLogger — INHERITS → uilogging.wot_plus.loggers.WotPlusViewCloseLogger (Runtime class __bases__)
- uilogging.wot_plus.loggers.WotPlusAccountDashboardWidgetLogger — DECLARES_METHOD → uilogging.wot_plus.loggers.WotPlusAccountDashboardWidgetLogger.logWidgetClickEvent (Runtime class dictionary)
- uilogging.wot_plus.loggers.WotPlusAccountDashboardWidgetLogger — INHERITS → uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- uilogging.wot_plus.loggers.WotPlusAccountDashboardWidgetLogger — INHERITS → uilogging.wot_plus.loggers.SubscriptionsStateMixin (Runtime class __bases__)
- uilogging.wot_plus.loggers.WotPlusEventLogger — DECLARES_METHOD → uilogging.wot_plus.loggers.WotPlusEventLogger.logClickEvent (Runtime class dictionary)
- uilogging.wot_plus.loggers.WotPlusEventLogger — DECLARES_METHOD → uilogging.wot_plus.loggers.WotPlusEventLogger.logCloseEvent (Runtime class dictionary)
- uilogging.wot_plus.loggers.WotPlusEventLogger — INHERITS → uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- uilogging.wot_plus.loggers.WotPlusHeaderLogger — DECLARES_METHOD → uilogging.wot_plus.loggers.WotPlusHeaderLogger.logClickEvent (Runtime class dictionary)
- uilogging.wot_plus.loggers.WotPlusHeaderLogger — INHERITS → uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- uilogging.wot_plus.loggers.WotPlusHeaderTooltipLogger — DECLARES_METHOD → uilogging.wot_plus.loggers.WotPlusHeaderTooltipLogger.onViewFinalize (Runtime class dictionary)
- uilogging.wot_plus.loggers.WotPlusHeaderTooltipLogger — INHERITS → uilogging.wot_plus.loggers.WotPlusViewLogger (Runtime class __bases__)
- uilogging.wot_plus.loggers.WotPlusInfoPageLogger — DECLARES_METHOD → uilogging.wot_plus.loggers.WotPlusInfoPageLogger.logInfoPage (Runtime class dictionary)
- uilogging.wot_plus.loggers.WotPlusInfoPageLogger — INHERITS → uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- uilogging.wot_plus.loggers.WotPlusInfoPageLogger — INHERITS → uilogging.wot_plus.loggers.SubscriptionsStateMixin (Runtime class __bases__)
- uilogging.wot_plus.loggers.WotPlusKeys — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.wot_plus.loggers.WotPlusLogActions — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.wot_plus.loggers.WotPlusReservesLogger — DECLARES_METHOD → uilogging.wot_plus.loggers.WotPlusReservesLogger.logClickEvent (Runtime class dictionary)
- uilogging.wot_plus.loggers.WotPlusReservesLogger — DECLARES_METHOD → uilogging.wot_plus.loggers.WotPlusReservesLogger.onViewFinalize (Runtime class dictionary)
- uilogging.wot_plus.loggers.WotPlusReservesLogger — INHERITS → uilogging.wot_plus.loggers.SubscriptionsStateMixin (Runtime class __bases__)
- uilogging.wot_plus.loggers.WotPlusReservesLogger — INHERITS → uilogging.wot_plus.loggers.WotPlusViewCloseLogger (Runtime class __bases__)
- uilogging.wot_plus.loggers.WotPlusRewardScreenLogger — INHERITS → uilogging.wot_plus.loggers.WotPlusViewCloseLogger (Runtime class __bases__)
- uilogging.wot_plus.loggers.WotPlusRewardTooltipLogger — INHERITS → uilogging.wot_plus.loggers.WotPlusViewLogger (Runtime class __bases__)
- uilogging.wot_plus.loggers.WotPlusStateStr — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.wot_plus.loggers.WotPlusState — INHERITS → enum.Enum (Runtime class __bases__)
- uilogging.wot_plus.loggers.WotPlusSubscriptionViewLogger — DECLARES_METHOD → uilogging.wot_plus.loggers.WotPlusSubscriptionViewLogger.logClickEvent (Runtime class dictionary)
- uilogging.wot_plus.loggers.WotPlusSubscriptionViewLogger — DECLARES_METHOD → uilogging.wot_plus.loggers.WotPlusSubscriptionViewLogger.onViewFinalize (Runtime class dictionary)
- uilogging.wot_plus.loggers.WotPlusSubscriptionViewLogger — INHERITS → uilogging.wot_plus.loggers.SubscriptionsStateMixin (Runtime class __bases__)
- uilogging.wot_plus.loggers.WotPlusSubscriptionViewLogger — INHERITS → uilogging.wot_plus.loggers.WotPlusViewCloseLogger (Runtime class __bases__)
- uilogging.wot_plus.loggers.WotPlusViewCloseLogger — DECLARES_METHOD → uilogging.wot_plus.loggers.WotPlusViewCloseLogger.logCloseEvent (Runtime class dictionary)
- uilogging.wot_plus.loggers.WotPlusViewCloseLogger — INHERITS → uilogging.wot_plus.loggers.WotPlusViewLogger (Runtime class __bases__)
- uilogging.wot_plus.loggers.WotPlusViewLogger — DECLARES_METHOD → uilogging.wot_plus.loggers.WotPlusViewLogger.onViewFinalize (Runtime class dictionary)
- uilogging.wot_plus.loggers.WotPlusViewLogger — DECLARES_METHOD → uilogging.wot_plus.loggers.WotPlusViewLogger.onViewInitialize (Runtime class dictionary)
- uilogging.wot_plus.loggers.WotPlusViewLogger — INHERITS → uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- uilogging.wot_plus.loggers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- uilogging.wot_plus.loggers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- uilogging.wot_plus.loggers — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:15Z | runtime_introspection | Read-only REPL inventory: 104 symbols and 105 relationships.
