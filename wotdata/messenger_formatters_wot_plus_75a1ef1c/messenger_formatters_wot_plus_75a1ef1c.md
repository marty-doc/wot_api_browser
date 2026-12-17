# messenger.formatters.wot_plus runtime API

- Module: messenger.formatters.wot_plus
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:05:14Z
- Symbols: 108
- Resources: 0

## Runtime symbols

### messenger.formatters.wot_plus

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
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
  "attribute_count": 15, 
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
  "attribute_count": 4, 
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
  "owner_class": "messenger.formatters.wot_plus.GeneralFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 147527, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 560, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.GeneralFormatter.getText

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.GeneralFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 147527, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 581, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.GeneralFormatter.getTitle

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.GeneralFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 147527, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 577, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.GeneralFormatter.getValues

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.GeneralFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 147527, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 585, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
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
  "attribute_count": 45, 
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
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleInvID", 
      "successCallback", 
      "errorCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.IWotPlusController.activateWotPlusDev

- Kind: method
- Signature: (self, expirySecondsInFuture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "expirySecondsInFuture"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.IWotPlusController.canBeProBoosted

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3336, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.IWotPlusController.getActiveSubscriptionPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.IWotPlusController.getBillingPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.IWotPlusController.getCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "tankmanRole"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.IWotPlusController.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.IWotPlusController.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.IWotPlusController.getFormattedDailyAttendanceBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.IWotPlusController.getGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.IWotPlusController.getMostPopularOptDevicesLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.IWotPlusController.getNextBillingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.IWotPlusController.getOptDeviceAssistPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.IWotPlusController.getProBoostActivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.IWotPlusController.getProBoostedVehicleInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.IWotPlusController.getSRCAssetManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.IWotPlusController.getServiceRecordBackgroundID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.IWotPlusController.getServiceRecordRibbonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.IWotPlusController.getSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3324, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.IWotPlusController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.IWotPlusController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.IWotPlusController.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.IWotPlusController.getVehicleIDWithIdleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.IWotPlusController.hasCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "tankmanRole"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3312, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.IWotPlusController.hasOptDeviceAssistLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.IWotPlusController.hasSteamSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.IWotPlusController.hasSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.IWotPlusController.hasVehicleCrewIdleXP

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleInvID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.IWotPlusController.isCrewAssistEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.IWotPlusController.isDailyAttendanceQuest

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.IWotPlusController.isFreeToDemount

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "device"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.IWotPlusController.isSubscriptionBoughtViaPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.IWotPlusController.isWotPlusVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.IWotPlusController.onDailyAttendanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.IWotPlusController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.IWotPlusController.selectIdleCrewXPVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleInvID", 
      "successCallback", 
      "errorCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.IWotPlusController.simulateNewGameDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.IWotPlusController.simulateWGMoneyBalanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.IWotPlusController.toggleWotPlusDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.IWotPlusController.validateCrewAssistOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.IWotPlusController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "orderSets"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 3320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.MessageData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

MessageData(data, settings)

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "messenger.formatters.wot_plus.MessageData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.MessageData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new MessageData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.MessageData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.MessageData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new MessageData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.MessageData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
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
  "attribute_count": 1, 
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
  "owner_class": "messenger.formatters.wot_plus.PassiveXPDeactivateDueToPostProgressionFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/wot_plus.py", 
    "first_line": 218, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.PassiveXpActivatedFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "messenger.formatters.wot_plus.PassiveXpActivatedFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/wot_plus.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.PassiveXpDeactivatedFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "messenger.formatters.wot_plus.PassiveXpDeactivatedFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/wot_plus.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.PassiveXpIncompatibleCrewFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "messenger.formatters.wot_plus.PassiveXpIncompatibleCrewFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/wot_plus.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.PassiveXpSwitchedFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "messenger.formatters.wot_plus.PassiveXpSwitchedFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/wot_plus.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.ProBoostActivatedFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "messenger.formatters.wot_plus.ProBoostActivatedFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/wot_plus.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.ProBoostDeactivatedFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "messenger.formatters.wot_plus.ProBoostDeactivatedFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/wot_plus.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.ProBoostSwitchFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "messenger.formatters.wot_plus.ProBoostSwitchFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/wot_plus.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.ServiceChannelFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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
  "owner_class": "messenger.formatters.wot_plus.ServiceChannelFormatter", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "data", 
      "key", 
      "priorityLevel", 
      "messageType", 
      "messageSubtype", 
      "decorator"
    ], 
    "code_flags": 147523, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 500, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.ServiceChannelFormatter.canBeEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.ServiceChannelFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 497, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.ServiceChannelFormatter.format

- Kind: method
- Signature: (self, data, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.ServiceChannelFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 147527, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 485, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.ServiceChannelFormatter.isAsync

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.ServiceChannelFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 494, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.ServiceChannelFormatter.isNotify

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.ServiceChannelFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 147523, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.WotPlusCoreUnlockedFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "messenger.formatters.wot_plus.WotPlusCoreUnlockedFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/wot_plus.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.WotPlusExpiredFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "messenger.formatters.wot_plus.WotPlusExpiredFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/wot_plus.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.WotPlusPeriodicityEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "attribute_count": 1, 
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
  "owner_class": "messenger.formatters.wot_plus.WotPlusProUnlockedFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/wot_plus.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.WotPlusRenewedFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "messenger.formatters.wot_plus.WotPlusRenewedFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/wot_plus.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.WotPlusRenewedFormatter.getText

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.WotPlusRenewedFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/wot_plus.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.WotPlusRenewedFormatter.getTitle

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.WotPlusRenewedFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/wot_plus.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.WotPlusSwitchFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "messenger.formatters.wot_plus.WotPlusSwitchFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "template"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/wot_plus.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.WotPlusTier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "attribute_count": 1, 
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
  "owner_class": "messenger.formatters.wot_plus.WotPlusUnlockedAwardFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/wot_plus.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.WotPlusUnlockedFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "messenger.formatters.wot_plus.WotPlusUnlockedFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/wot_plus.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.WotPlusUpgradeFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "owner_class": "messenger.formatters.wot_plus.WotPlusUpgradeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/wot_plus.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.WotPlusUpgradeFormatter.getTitle

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus.WotPlusUpgradeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/wot_plus.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus._WotPlusDateTimeFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "owner_class": "messenger.formatters.wot_plus._WotPlusDateTimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/wot_plus.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus._WotPlusPeriodicityTimeFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "owner_class": "messenger.formatters.wot_plus._WotPlusPeriodicityTimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/wot_plus.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus._WotPlusPeriodicityTimeFormatter.getText

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.wot_plus._WotPlusPeriodicityTimeFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/wot_plus.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.getRegionalDateTime

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "timestamp", 
      "dateTimeFormat", 
      "isConvertedToLocal"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/formatters/date_time.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.getUserName

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleType", 
      "textPrefix"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 3071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.getVehicleNameFromVehicleCD

- Kind: function
- Signature: (message, messageDataKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "message", 
      "messageDataKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/wot_plus.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### messenger.formatters.wot_plus.getVehicleType

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "compactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/vehicles.py", 
    "first_line": 5092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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

- 2026-12-17T13:05:14Z | runtime_introspection | Read-only REPL inventory: 108 symbols and 104 relationships.
