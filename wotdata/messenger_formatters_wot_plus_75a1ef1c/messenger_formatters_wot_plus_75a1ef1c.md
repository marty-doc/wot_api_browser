# messenger.formatters.wot_plus runtime API

- Module: messenger.formatters.wot_plus
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:07Z
- Symbols: 108
- Resources: 0

## Runtime symbols

### messenger.formatters.wot_plus

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "DateTimeFormatsEnum", 
    "GeneralFormatter", 
    "IS_CHINA", 
    "IWotPlusController", 
    "MessageData", 
    "PRO_THRESHOLD_DAYS", 
    "PassiveXPDeactivateDueToPostProgressionFormatter", 
    "PassiveXpActivatedFormatter", 
    "PassiveXpDeactivatedFormatter", 
    "PassiveXpIncompatibleCrewFormatter", 
    "PassiveXpSwitchedFormatter", 
    "ProBoostActivatedFormatter", 
    "ProBoostDeactivatedFormatter", 
    "ProBoostSwitchFormatter", 
    "R", 
    "ServiceChannelFormatter", 
    "WotPlusCoreUnlockedFormatter", 
    "WotPlusExpiredFormatter", 
    "WotPlusPeriodicityEnum", 
    "WotPlusProUnlockedFormatter", 
    "WotPlusRenewedFormatter", 
    "WotPlusSwitchFormatter", 
    "WotPlusTier", 
    "WotPlusUnlockedAwardFormatter", 
    "WotPlusUnlockedFormatter", 
    "WotPlusUpgradeFormatter", 
    "_WotPlusDateTimeFormatter", 
    "_WotPlusPeriodicityTimeFormatter", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "g_settings", 
    "getRegionalDateTime", 
    "getUserName", 
    "getVehicleNameFromVehicleCD", 
    "getVehicleType", 
    "typing"
  ]
}

### messenger.formatters.wot_plus.DateTimeFormatsEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "DAYMONTHABBREVIATED", 
    "DAYMONTHABBREVIATEDTIME", 
    "DAYMONTHFULL", 
    "DAYMONTHFULLTIME", 
    "DAYMONTHNUMERIC", 
    "FULLDATE", 
    "FULLDATETIME", 
    "FULLTIME", 
    "SHORTDATE", 
    "SHORTDATETIME", 
    "SHORTTIME", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### messenger.formatters.wot_plus.GeneralFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getCtx", 
    "getText", 
    "getTitle", 
    "getValues"
  ], 
  "bases": [
    "messenger.formatters.service_channel.SimpleFormatter"
  ]
}

### messenger.formatters.wot_plus.GeneralFormatter.getCtx

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.GeneralFormatter"
}

### messenger.formatters.wot_plus.GeneralFormatter.getText

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.GeneralFormatter"
}

### messenger.formatters.wot_plus.GeneralFormatter.getTitle

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.GeneralFormatter"
}

### messenger.formatters.wot_plus.GeneralFormatter.getValues

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.GeneralFormatter"
}

### messenger.formatters.wot_plus.IS_CHINA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### messenger.formatters.wot_plus.IWotPlusController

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

### messenger.formatters.wot_plus.IWotPlusController.activateProBoostOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

### messenger.formatters.wot_plus.IWotPlusController.activateWotPlusDev

- Kind: method
- Signature: (self, expirySecondsInFuture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

### messenger.formatters.wot_plus.IWotPlusController.canBeProBoosted

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

### messenger.formatters.wot_plus.IWotPlusController.getActiveSubscriptionPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

### messenger.formatters.wot_plus.IWotPlusController.getBillingPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

### messenger.formatters.wot_plus.IWotPlusController.getCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

### messenger.formatters.wot_plus.IWotPlusController.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

### messenger.formatters.wot_plus.IWotPlusController.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

### messenger.formatters.wot_plus.IWotPlusController.getFormattedDailyAttendanceBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

### messenger.formatters.wot_plus.IWotPlusController.getGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

### messenger.formatters.wot_plus.IWotPlusController.getMostPopularOptDevicesLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

### messenger.formatters.wot_plus.IWotPlusController.getNextBillingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

### messenger.formatters.wot_plus.IWotPlusController.getOptDeviceAssistPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

### messenger.formatters.wot_plus.IWotPlusController.getProBoostActivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

### messenger.formatters.wot_plus.IWotPlusController.getProBoostedVehicleInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

### messenger.formatters.wot_plus.IWotPlusController.getSRCAssetManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

### messenger.formatters.wot_plus.IWotPlusController.getServiceRecordBackgroundID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

### messenger.formatters.wot_plus.IWotPlusController.getServiceRecordRibbonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

### messenger.formatters.wot_plus.IWotPlusController.getSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

### messenger.formatters.wot_plus.IWotPlusController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

### messenger.formatters.wot_plus.IWotPlusController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

### messenger.formatters.wot_plus.IWotPlusController.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

### messenger.formatters.wot_plus.IWotPlusController.getVehicleIDWithIdleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

### messenger.formatters.wot_plus.IWotPlusController.hasCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

### messenger.formatters.wot_plus.IWotPlusController.hasOptDeviceAssistLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

### messenger.formatters.wot_plus.IWotPlusController.hasSteamSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

### messenger.formatters.wot_plus.IWotPlusController.hasSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

### messenger.formatters.wot_plus.IWotPlusController.hasVehicleCrewIdleXP

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

### messenger.formatters.wot_plus.IWotPlusController.isCrewAssistEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

### messenger.formatters.wot_plus.IWotPlusController.isDailyAttendanceQuest

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

### messenger.formatters.wot_plus.IWotPlusController.isFreeToDemount

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

### messenger.formatters.wot_plus.IWotPlusController.isSubscriptionBoughtViaPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

### messenger.formatters.wot_plus.IWotPlusController.isWotPlusVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

### messenger.formatters.wot_plus.IWotPlusController.onDailyAttendanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

### messenger.formatters.wot_plus.IWotPlusController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

### messenger.formatters.wot_plus.IWotPlusController.selectIdleCrewXPVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

### messenger.formatters.wot_plus.IWotPlusController.simulateNewGameDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

### messenger.formatters.wot_plus.IWotPlusController.simulateWGMoneyBalanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

### messenger.formatters.wot_plus.IWotPlusController.toggleWotPlusDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

### messenger.formatters.wot_plus.IWotPlusController.validateCrewAssistOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController"
}

### messenger.formatters.wot_plus.MessageData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

MessageData(data, settings)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "data", 
    "settings"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### messenger.formatters.wot_plus.MessageData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.MessageData"
}

### messenger.formatters.wot_plus.MessageData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new MessageData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.MessageData"
}

### messenger.formatters.wot_plus.MessageData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new MessageData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.MessageData"
}

### messenger.formatters.wot_plus.MessageData.data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.wot_plus.MessageData"
}

### messenger.formatters.wot_plus.MessageData.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.wot_plus.MessageData"
}

### messenger.formatters.wot_plus.PRO_THRESHOLD_DAYS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### messenger.formatters.wot_plus.PassiveXPDeactivateDueToPostProgressionFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getValues"
  ], 
  "bases": [
    "messenger.formatters.service_channel.GeneralFormatter"
  ]
}

### messenger.formatters.wot_plus.PassiveXPDeactivateDueToPostProgressionFormatter.getValues

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.PassiveXPDeactivateDueToPostProgressionFormatter"
}

### messenger.formatters.wot_plus.PassiveXpActivatedFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getText"
  ], 
  "bases": [
    "messenger.formatters.service_channel.GeneralFormatter"
  ]
}

### messenger.formatters.wot_plus.PassiveXpActivatedFormatter.getText

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.PassiveXpActivatedFormatter"
}

### messenger.formatters.wot_plus.PassiveXpDeactivatedFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getText"
  ], 
  "bases": [
    "messenger.formatters.service_channel.GeneralFormatter"
  ]
}

### messenger.formatters.wot_plus.PassiveXpDeactivatedFormatter.getText

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.PassiveXpDeactivatedFormatter"
}

### messenger.formatters.wot_plus.PassiveXpIncompatibleCrewFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getValues"
  ], 
  "bases": [
    "messenger.formatters.service_channel.GeneralFormatter"
  ]
}

### messenger.formatters.wot_plus.PassiveXpIncompatibleCrewFormatter.getValues

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.PassiveXpIncompatibleCrewFormatter"
}

### messenger.formatters.wot_plus.PassiveXpSwitchedFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getValues"
  ], 
  "bases": [
    "messenger.formatters.service_channel.GeneralFormatter"
  ]
}

### messenger.formatters.wot_plus.PassiveXpSwitchedFormatter.getValues

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.PassiveXpSwitchedFormatter"
}

### messenger.formatters.wot_plus.ProBoostActivatedFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getValues"
  ], 
  "bases": [
    "messenger.formatters.service_channel.GeneralFormatter"
  ]
}

### messenger.formatters.wot_plus.ProBoostActivatedFormatter.getValues

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.ProBoostActivatedFormatter"
}

### messenger.formatters.wot_plus.ProBoostDeactivatedFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getValues"
  ], 
  "bases": [
    "messenger.formatters.service_channel.GeneralFormatter"
  ]
}

### messenger.formatters.wot_plus.ProBoostDeactivatedFormatter.getValues

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.ProBoostDeactivatedFormatter"
}

### messenger.formatters.wot_plus.ProBoostSwitchFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getValues"
  ], 
  "bases": [
    "messenger.formatters.service_channel.GeneralFormatter"
  ]
}

### messenger.formatters.wot_plus.ProBoostSwitchFormatter.getValues

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.ProBoostSwitchFormatter"
}

### messenger.formatters.wot_plus.ServiceChannelFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_getGuiSettings", 
    "canBeEmpty", 
    "format", 
    "isAsync", 
    "isNotify"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.formatters.wot_plus.ServiceChannelFormatter._getGuiSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.ServiceChannelFormatter"
}

### messenger.formatters.wot_plus.ServiceChannelFormatter.canBeEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.ServiceChannelFormatter"
}

### messenger.formatters.wot_plus.ServiceChannelFormatter.format

- Kind: method
- Signature: (self, data, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.ServiceChannelFormatter"
}

### messenger.formatters.wot_plus.ServiceChannelFormatter.isAsync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.ServiceChannelFormatter"
}

### messenger.formatters.wot_plus.ServiceChannelFormatter.isNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.ServiceChannelFormatter"
}

### messenger.formatters.wot_plus.WotPlusCoreUnlockedFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getPeriodicityMessageText"
  ], 
  "bases": [
    "messenger.formatters.wot_plus._WotPlusPeriodicityTimeFormatter"
  ]
}

### messenger.formatters.wot_plus.WotPlusCoreUnlockedFormatter._getPeriodicityMessageText

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.WotPlusCoreUnlockedFormatter"
}

### messenger.formatters.wot_plus.WotPlusExpiredFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getTitle"
  ], 
  "bases": [
    "messenger.formatters.wot_plus._WotPlusDateTimeFormatter"
  ]
}

### messenger.formatters.wot_plus.WotPlusExpiredFormatter.getTitle

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.WotPlusExpiredFormatter"
}

### messenger.formatters.wot_plus.WotPlusPeriodicityEnum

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

### messenger.formatters.wot_plus.WotPlusProUnlockedFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getPeriodicityMessageText"
  ], 
  "bases": [
    "messenger.formatters.wot_plus._WotPlusPeriodicityTimeFormatter"
  ]
}

### messenger.formatters.wot_plus.WotPlusProUnlockedFormatter._getPeriodicityMessageText

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.WotPlusProUnlockedFormatter"
}

### messenger.formatters.wot_plus.WotPlusRenewedFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getPeriodicityMessageText", 
    "getText", 
    "getTitle"
  ], 
  "bases": [
    "messenger.formatters.wot_plus._WotPlusPeriodicityTimeFormatter"
  ]
}

### messenger.formatters.wot_plus.WotPlusRenewedFormatter._getPeriodicityMessageText

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.WotPlusRenewedFormatter"
}

### messenger.formatters.wot_plus.WotPlusRenewedFormatter.getText

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.WotPlusRenewedFormatter"
}

### messenger.formatters.wot_plus.WotPlusRenewedFormatter.getTitle

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.WotPlusRenewedFormatter"
}

### messenger.formatters.wot_plus.WotPlusSwitchFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.ServiceChannelFormatter"
  ]
}

### messenger.formatters.wot_plus.WotPlusSwitchFormatter.format

- Kind: method
- Signature: (self, template, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.WotPlusSwitchFormatter"
}

### messenger.formatters.wot_plus.WotPlusTier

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

### messenger.formatters.wot_plus.WotPlusUnlockedAwardFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "format"
  ], 
  "bases": [
    "messenger.formatters.service_channel.GeneralFormatter"
  ]
}

### messenger.formatters.wot_plus.WotPlusUnlockedAwardFormatter.format

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.WotPlusUnlockedAwardFormatter"
}

### messenger.formatters.wot_plus.WotPlusUnlockedFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getPeriodicityMessageText"
  ], 
  "bases": [
    "messenger.formatters.wot_plus._WotPlusPeriodicityTimeFormatter"
  ]
}

### messenger.formatters.wot_plus.WotPlusUnlockedFormatter._getPeriodicityMessageText

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.WotPlusUnlockedFormatter"
}

### messenger.formatters.wot_plus.WotPlusUpgradeFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getText", 
    "getTitle"
  ], 
  "bases": [
    "messenger.formatters.wot_plus._WotPlusPeriodicityTimeFormatter"
  ]
}

### messenger.formatters.wot_plus.WotPlusUpgradeFormatter.getText

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.WotPlusUpgradeFormatter"
}

### messenger.formatters.wot_plus.WotPlusUpgradeFormatter.getTitle

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.WotPlusUpgradeFormatter"
}

### messenger.formatters.wot_plus._WotPlusDateTimeFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getConvertedDateTime", 
    "_wotPlusCtrl"
  ], 
  "bases": [
    "messenger.formatters.service_channel.GeneralFormatter"
  ]
}

### messenger.formatters.wot_plus._WotPlusDateTimeFormatter._getConvertedDateTime

- Kind: method
- Signature: (self, dTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus._WotPlusDateTimeFormatter"
}

### messenger.formatters.wot_plus._WotPlusPeriodicityTimeFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getPeriodicityMessageText", 
    "getText"
  ], 
  "bases": [
    "messenger.formatters.wot_plus._WotPlusDateTimeFormatter"
  ]
}

### messenger.formatters.wot_plus._WotPlusPeriodicityTimeFormatter._getPeriodicityMessageText

- Kind: method
- Signature: (self, message)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus._WotPlusPeriodicityTimeFormatter"
}

### messenger.formatters.wot_plus._WotPlusPeriodicityTimeFormatter.getText

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus._WotPlusPeriodicityTimeFormatter"
}

### messenger.formatters.wot_plus.getRegionalDateTime

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.formatters.wot_plus.getUserName

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.formatters.wot_plus.getVehicleNameFromVehicleCD

- Kind: function
- Signature: (message, messageDataKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### messenger.formatters.wot_plus.getVehicleType

- Kind: function
- Signature: (compactDescr)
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

- messenger.formatters.wot_plus.DateTimeFormatsEnum — INHERITS → enum.Enum (Runtime class __bases__)
- messenger.formatters.wot_plus.GeneralFormatter — DECLARES_METHOD → messenger.formatters.wot_plus.GeneralFormatter.getCtx (Runtime class dictionary)
- messenger.formatters.wot_plus.GeneralFormatter — DECLARES_METHOD → messenger.formatters.wot_plus.GeneralFormatter.getText (Runtime class dictionary)
- messenger.formatters.wot_plus.GeneralFormatter — DECLARES_METHOD → messenger.formatters.wot_plus.GeneralFormatter.getTitle (Runtime class dictionary)
- messenger.formatters.wot_plus.GeneralFormatter — DECLARES_METHOD → messenger.formatters.wot_plus.GeneralFormatter.getValues (Runtime class dictionary)
- messenger.formatters.wot_plus.GeneralFormatter — INHERITS → messenger.formatters.service_channel.SimpleFormatter (Runtime class __bases__)
- messenger.formatters.wot_plus.IWotPlusController — DECLARES_METHOD → messenger.formatters.wot_plus.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController — DECLARES_METHOD → messenger.formatters.wot_plus.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController — DECLARES_METHOD → messenger.formatters.wot_plus.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController — DECLARES_METHOD → messenger.formatters.wot_plus.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController — DECLARES_METHOD → messenger.formatters.wot_plus.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController — DECLARES_METHOD → messenger.formatters.wot_plus.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController — DECLARES_METHOD → messenger.formatters.wot_plus.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController — DECLARES_METHOD → messenger.formatters.wot_plus.IWotPlusController.getExpiryTime (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController — DECLARES_METHOD → messenger.formatters.wot_plus.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController — DECLARES_METHOD → messenger.formatters.wot_plus.IWotPlusController.getGoldReserve (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController — DECLARES_METHOD → messenger.formatters.wot_plus.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController — DECLARES_METHOD → messenger.formatters.wot_plus.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController — DECLARES_METHOD → messenger.formatters.wot_plus.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController — DECLARES_METHOD → messenger.formatters.wot_plus.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController — DECLARES_METHOD → messenger.formatters.wot_plus.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController — DECLARES_METHOD → messenger.formatters.wot_plus.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController — DECLARES_METHOD → messenger.formatters.wot_plus.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController — DECLARES_METHOD → messenger.formatters.wot_plus.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController — DECLARES_METHOD → messenger.formatters.wot_plus.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController — DECLARES_METHOD → messenger.formatters.wot_plus.IWotPlusController.getStartTime (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController — DECLARES_METHOD → messenger.formatters.wot_plus.IWotPlusController.getState (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController — DECLARES_METHOD → messenger.formatters.wot_plus.IWotPlusController.getTier (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController — DECLARES_METHOD → messenger.formatters.wot_plus.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController — DECLARES_METHOD → messenger.formatters.wot_plus.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController — DECLARES_METHOD → messenger.formatters.wot_plus.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController — DECLARES_METHOD → messenger.formatters.wot_plus.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController — DECLARES_METHOD → messenger.formatters.wot_plus.IWotPlusController.hasSubscription (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController — DECLARES_METHOD → messenger.formatters.wot_plus.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController — DECLARES_METHOD → messenger.formatters.wot_plus.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController — DECLARES_METHOD → messenger.formatters.wot_plus.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController — DECLARES_METHOD → messenger.formatters.wot_plus.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController — DECLARES_METHOD → messenger.formatters.wot_plus.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController — DECLARES_METHOD → messenger.formatters.wot_plus.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController — DECLARES_METHOD → messenger.formatters.wot_plus.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController — DECLARES_METHOD → messenger.formatters.wot_plus.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController — DECLARES_METHOD → messenger.formatters.wot_plus.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController — DECLARES_METHOD → messenger.formatters.wot_plus.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController — DECLARES_METHOD → messenger.formatters.wot_plus.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController — DECLARES_METHOD → messenger.formatters.wot_plus.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController — DECLARES_METHOD → messenger.formatters.wot_plus.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- messenger.formatters.wot_plus.IWotPlusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- messenger.formatters.wot_plus.MessageData — DECLARES_METHOD → messenger.formatters.wot_plus.MessageData._asdict (Runtime class dictionary)
- messenger.formatters.wot_plus.MessageData — DECLARES_METHOD → messenger.formatters.wot_plus.MessageData._make (Runtime class dictionary)
- messenger.formatters.wot_plus.MessageData — DECLARES_METHOD → messenger.formatters.wot_plus.MessageData._replace (Runtime class dictionary)
- messenger.formatters.wot_plus.MessageData — DECLARES_PROPERTY → messenger.formatters.wot_plus.MessageData.data (Runtime property descriptor)
- messenger.formatters.wot_plus.MessageData — DECLARES_PROPERTY → messenger.formatters.wot_plus.MessageData.settings (Runtime property descriptor)
- messenger.formatters.wot_plus.MessageData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- messenger.formatters.wot_plus.PassiveXPDeactivateDueToPostProgressionFormatter — DECLARES_METHOD → messenger.formatters.wot_plus.PassiveXPDeactivateDueToPostProgressionFormatter.getValues (Runtime class dictionary)
- messenger.formatters.wot_plus.PassiveXPDeactivateDueToPostProgressionFormatter — INHERITS → messenger.formatters.service_channel.GeneralFormatter (Runtime class __bases__)
- messenger.formatters.wot_plus.PassiveXpActivatedFormatter — DECLARES_METHOD → messenger.formatters.wot_plus.PassiveXpActivatedFormatter.getText (Runtime class dictionary)
- messenger.formatters.wot_plus.PassiveXpActivatedFormatter — INHERITS → messenger.formatters.service_channel.GeneralFormatter (Runtime class __bases__)
- messenger.formatters.wot_plus.PassiveXpDeactivatedFormatter — DECLARES_METHOD → messenger.formatters.wot_plus.PassiveXpDeactivatedFormatter.getText (Runtime class dictionary)
- messenger.formatters.wot_plus.PassiveXpDeactivatedFormatter — INHERITS → messenger.formatters.service_channel.GeneralFormatter (Runtime class __bases__)
- messenger.formatters.wot_plus.PassiveXpIncompatibleCrewFormatter — DECLARES_METHOD → messenger.formatters.wot_plus.PassiveXpIncompatibleCrewFormatter.getValues (Runtime class dictionary)
- messenger.formatters.wot_plus.PassiveXpIncompatibleCrewFormatter — INHERITS → messenger.formatters.service_channel.GeneralFormatter (Runtime class __bases__)
- messenger.formatters.wot_plus.PassiveXpSwitchedFormatter — DECLARES_METHOD → messenger.formatters.wot_plus.PassiveXpSwitchedFormatter.getValues (Runtime class dictionary)
- messenger.formatters.wot_plus.PassiveXpSwitchedFormatter — INHERITS → messenger.formatters.service_channel.GeneralFormatter (Runtime class __bases__)
- messenger.formatters.wot_plus.ProBoostActivatedFormatter — DECLARES_METHOD → messenger.formatters.wot_plus.ProBoostActivatedFormatter.getValues (Runtime class dictionary)
- messenger.formatters.wot_plus.ProBoostActivatedFormatter — INHERITS → messenger.formatters.service_channel.GeneralFormatter (Runtime class __bases__)
- messenger.formatters.wot_plus.ProBoostDeactivatedFormatter — DECLARES_METHOD → messenger.formatters.wot_plus.ProBoostDeactivatedFormatter.getValues (Runtime class dictionary)
- messenger.formatters.wot_plus.ProBoostDeactivatedFormatter — INHERITS → messenger.formatters.service_channel.GeneralFormatter (Runtime class __bases__)
- messenger.formatters.wot_plus.ProBoostSwitchFormatter — DECLARES_METHOD → messenger.formatters.wot_plus.ProBoostSwitchFormatter.getValues (Runtime class dictionary)
- messenger.formatters.wot_plus.ProBoostSwitchFormatter — INHERITS → messenger.formatters.service_channel.GeneralFormatter (Runtime class __bases__)
- messenger.formatters.wot_plus.ServiceChannelFormatter — DECLARES_METHOD → messenger.formatters.wot_plus.ServiceChannelFormatter._getGuiSettings (Runtime class dictionary)
- messenger.formatters.wot_plus.ServiceChannelFormatter — DECLARES_METHOD → messenger.formatters.wot_plus.ServiceChannelFormatter.canBeEmpty (Runtime class dictionary)
- messenger.formatters.wot_plus.ServiceChannelFormatter — DECLARES_METHOD → messenger.formatters.wot_plus.ServiceChannelFormatter.format (Runtime class dictionary)
- messenger.formatters.wot_plus.ServiceChannelFormatter — DECLARES_METHOD → messenger.formatters.wot_plus.ServiceChannelFormatter.isAsync (Runtime class dictionary)
- messenger.formatters.wot_plus.ServiceChannelFormatter — DECLARES_METHOD → messenger.formatters.wot_plus.ServiceChannelFormatter.isNotify (Runtime class dictionary)
- messenger.formatters.wot_plus.ServiceChannelFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.formatters.wot_plus.WotPlusCoreUnlockedFormatter — DECLARES_METHOD → messenger.formatters.wot_plus.WotPlusCoreUnlockedFormatter._getPeriodicityMessageText (Runtime class dictionary)
- messenger.formatters.wot_plus.WotPlusCoreUnlockedFormatter — INHERITS → messenger.formatters.wot_plus._WotPlusPeriodicityTimeFormatter (Runtime class __bases__)
- messenger.formatters.wot_plus.WotPlusExpiredFormatter — DECLARES_METHOD → messenger.formatters.wot_plus.WotPlusExpiredFormatter.getTitle (Runtime class dictionary)
- messenger.formatters.wot_plus.WotPlusExpiredFormatter — INHERITS → messenger.formatters.wot_plus._WotPlusDateTimeFormatter (Runtime class __bases__)
- messenger.formatters.wot_plus.WotPlusPeriodicityEnum — INHERITS → enum.IntEnum (Runtime class __bases__)
- messenger.formatters.wot_plus.WotPlusProUnlockedFormatter — DECLARES_METHOD → messenger.formatters.wot_plus.WotPlusProUnlockedFormatter._getPeriodicityMessageText (Runtime class dictionary)
- messenger.formatters.wot_plus.WotPlusProUnlockedFormatter — INHERITS → messenger.formatters.wot_plus._WotPlusPeriodicityTimeFormatter (Runtime class __bases__)
- messenger.formatters.wot_plus.WotPlusRenewedFormatter — DECLARES_METHOD → messenger.formatters.wot_plus.WotPlusRenewedFormatter._getPeriodicityMessageText (Runtime class dictionary)
- messenger.formatters.wot_plus.WotPlusRenewedFormatter — DECLARES_METHOD → messenger.formatters.wot_plus.WotPlusRenewedFormatter.getText (Runtime class dictionary)
- messenger.formatters.wot_plus.WotPlusRenewedFormatter — DECLARES_METHOD → messenger.formatters.wot_plus.WotPlusRenewedFormatter.getTitle (Runtime class dictionary)
- messenger.formatters.wot_plus.WotPlusRenewedFormatter — INHERITS → messenger.formatters.wot_plus._WotPlusPeriodicityTimeFormatter (Runtime class __bases__)
- messenger.formatters.wot_plus.WotPlusSwitchFormatter — DECLARES_METHOD → messenger.formatters.wot_plus.WotPlusSwitchFormatter.format (Runtime class dictionary)
- messenger.formatters.wot_plus.WotPlusSwitchFormatter — INHERITS → messenger.formatters.service_channel.ServiceChannelFormatter (Runtime class __bases__)
- messenger.formatters.wot_plus.WotPlusTier — INHERITS → __builtin__.object (Runtime class __bases__)
- messenger.formatters.wot_plus.WotPlusUnlockedAwardFormatter — DECLARES_METHOD → messenger.formatters.wot_plus.WotPlusUnlockedAwardFormatter.format (Runtime class dictionary)
- messenger.formatters.wot_plus.WotPlusUnlockedAwardFormatter — INHERITS → messenger.formatters.service_channel.GeneralFormatter (Runtime class __bases__)
- messenger.formatters.wot_plus.WotPlusUnlockedFormatter — DECLARES_METHOD → messenger.formatters.wot_plus.WotPlusUnlockedFormatter._getPeriodicityMessageText (Runtime class dictionary)
- messenger.formatters.wot_plus.WotPlusUnlockedFormatter — INHERITS → messenger.formatters.wot_plus._WotPlusPeriodicityTimeFormatter (Runtime class __bases__)
- messenger.formatters.wot_plus.WotPlusUpgradeFormatter — DECLARES_METHOD → messenger.formatters.wot_plus.WotPlusUpgradeFormatter.getText (Runtime class dictionary)
- messenger.formatters.wot_plus.WotPlusUpgradeFormatter — DECLARES_METHOD → messenger.formatters.wot_plus.WotPlusUpgradeFormatter.getTitle (Runtime class dictionary)
- messenger.formatters.wot_plus.WotPlusUpgradeFormatter — INHERITS → messenger.formatters.wot_plus._WotPlusPeriodicityTimeFormatter (Runtime class __bases__)
- messenger.formatters.wot_plus._WotPlusDateTimeFormatter — DECLARES_METHOD → messenger.formatters.wot_plus._WotPlusDateTimeFormatter._getConvertedDateTime (Runtime class dictionary)
- messenger.formatters.wot_plus._WotPlusDateTimeFormatter — INHERITS → messenger.formatters.service_channel.GeneralFormatter (Runtime class __bases__)
- messenger.formatters.wot_plus._WotPlusPeriodicityTimeFormatter — DECLARES_METHOD → messenger.formatters.wot_plus._WotPlusPeriodicityTimeFormatter._getPeriodicityMessageText (Runtime class dictionary)
- messenger.formatters.wot_plus._WotPlusPeriodicityTimeFormatter — DECLARES_METHOD → messenger.formatters.wot_plus._WotPlusPeriodicityTimeFormatter.getText (Runtime class dictionary)
- messenger.formatters.wot_plus._WotPlusPeriodicityTimeFormatter — INHERITS → messenger.formatters.wot_plus._WotPlusDateTimeFormatter (Runtime class __bases__)
- messenger.formatters.wot_plus — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- messenger.formatters.wot_plus — IMPORTS → helpers.dependency (Runtime module namespace reference)
- messenger.formatters.wot_plus — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:07Z | runtime_introspection | Read-only REPL inventory: 108 symbols and 104 relationships.
