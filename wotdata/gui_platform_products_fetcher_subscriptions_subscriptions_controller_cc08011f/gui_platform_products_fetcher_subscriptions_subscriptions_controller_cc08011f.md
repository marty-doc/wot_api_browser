# gui.platform.products_fetcher.subscriptions.subscriptions_controller runtime API

- Module: gui.platform.products_fetcher.subscriptions.subscriptions_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:26Z
- Symbols: 97
- Resources: 0

## Runtime symbols

### gui.platform.products_fetcher.subscriptions.subscriptions_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION


Module takes care of subscription products on platform.

To receive product from platform usually we do 2 steps.

1. receive list of products from platform storefront named "player_subscriptions"
2. obtain detailed information per product, link on product detail is stored by product from first request.

For now we support two types of subscriptions Prime Gaming subscription or Wot Plus subscription.
This subscription products are defined with PrimeGamingDescriptor or WotPlusDescriptor.
Descriptors are stored in SubscriptionProductsFetchController._fetchResult.products.
Descriptors have 24 hours cache.


Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "AsyncReturn", 
    "CURRENT_REALM", 
    "IWGNPGeneralRequestController", 
    "IWotPlusController", 
    "PRIME_GAMING_SUBSCRIPTION_PRODUCT", 
    "PlatformSubscriptionsParams", 
    "PrimeGamingDescriptor", 
    "ProductsFetchController", 
    "RS_TIER", 
    "StatusTypes", 
    "SubscriptionDescriptor", 
    "SubscriptionProductsFetchController", 
    "WOT_PLUS_TIER_TO_DESCRIPTOR_MAP", 
    "WotPlusDescriptor", 
    "WotPlusProDescriptor", 
    "WotPlusTier", 
    "_PlatformProductListParams", 
    "_logger", 
    "dependency", 
    "getLanguageCode", 
    "logging", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.AsyncReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.CURRENT_REALM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWGNPGeneralRequestController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getAccountCountry"
  ], 
  "bases": [
    "skeletons.gui.platform.wgnp_controllers.IWGNPRequestController"
  ]
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWGNPGeneralRequestController.getAccountCountry

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWGNPGeneralRequestController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController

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

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.activateProBoostOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController", 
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

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.activateWotPlusDev

- Kind: method
- Signature: (self, expirySecondsInFuture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController", 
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

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.canBeProBoosted

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController", 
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

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getActiveSubscriptionPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController", 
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

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getBillingPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController", 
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

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController", 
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

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController", 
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

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController", 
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

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getFormattedDailyAttendanceBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController", 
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

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController", 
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

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getMostPopularOptDevicesLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController", 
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

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getNextBillingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController", 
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

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getOptDeviceAssistPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController", 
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

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getProBoostActivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController", 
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

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getProBoostedVehicleInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController", 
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

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getSRCAssetManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController", 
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

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getServiceRecordBackgroundID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController", 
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

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getServiceRecordRibbonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController", 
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

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController", 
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

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController", 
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

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController", 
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

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController", 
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

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getVehicleIDWithIdleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController", 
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

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.hasCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController", 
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

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.hasOptDeviceAssistLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController", 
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

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.hasSteamSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController", 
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

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.hasSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController", 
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

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.hasVehicleCrewIdleXP

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController", 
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

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.isCrewAssistEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController", 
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

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.isDailyAttendanceQuest

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController", 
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

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.isFreeToDemount

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController", 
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

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.isSubscriptionBoughtViaPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController", 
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

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.isWotPlusVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController", 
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

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.onDailyAttendanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController", 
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

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController", 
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

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.selectIdleCrewXPVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController", 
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

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.simulateNewGameDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController", 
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

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.simulateWGMoneyBalanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController", 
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

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.toggleWotPlusDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController", 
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

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.validateCrewAssistOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController", 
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

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.PRIME_GAMING_SUBSCRIPTION_PRODUCT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.PlatformSubscriptionsParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_PlatformSubscriptionsParams__wgnpCountryController", 
    "language", 
    "setCountry", 
    "storefront"
  ], 
  "bases": [
    "gui.platform.products_fetcher.controller._PlatformProductListParams"
  ]
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.PlatformSubscriptionsParams.setCountry

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.PlatformSubscriptionsParams", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_PrimeGamingDescriptor__PRIME_GAMING_FILTER_STR", 
    "_PrimeGamingDescriptor__eventsCache", 
    "_PrimeGamingDescriptor__offersProvider", 
    "_PrimeGamingDescriptor__twitchFilterFunc", 
    "_onServerSettingsChange", 
    "expirationTime", 
    "getOfferID", 
    "getOfferToken", 
    "getPrimeGamingQuest", 
    "hasDepotRewards", 
    "isRewardsClaimed", 
    "isSubscribed"
  ], 
  "bases": [
    "gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor"
  ]
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor._PrimeGamingDescriptor__twitchFilterFunc

- Kind: method
- Signature: (self, q)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "q"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/subscriptions/subscription_descriptors.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor._onServerSettingsChange

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/subscriptions/subscription_descriptors.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor.expirationTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor"
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor.getOfferID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/subscriptions/subscription_descriptors.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor.getOfferToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/subscriptions/subscription_descriptors.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor.getPrimeGamingQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/subscriptions/subscription_descriptors.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor.hasDepotRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/subscriptions/subscription_descriptors.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor.isRewardsClaimed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/subscriptions/subscription_descriptors.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor.isSubscribed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor"
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_createDescriptors", 
    "_requestProducts", 
    "_webCtrl", 
    "dataGetKey", 
    "defaultProductDescriptor", 
    "downloadRequired", 
    "getProducts", 
    "platformFetchCtx", 
    "platformParams", 
    "productIDToDescriptor", 
    "reset"
  ], 
  "bases": [
    "gui.platform.products_fetcher.controller.FetchController", 
    "skeletons.gui.platform.product_fetch_controller.IProductFetchController"
  ]
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController._createDescriptors

- Kind: method
- Signature: (self, productsData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "productsData"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/controller.py", 
    "first_line": 247, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController._requestProducts

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController.getProducts

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/controller.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.RS_TIER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.StatusTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ADDED", 
    "ADD_NEEDED", 
    "CONFIRMATION_SENT", 
    "CONFIRMED", 
    "PROCESSING", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_connectionMgr", 
    "_getEvents", 
    "_lobbyContext", 
    "_onServerSettingsChange", 
    "expirationTime", 
    "getOfferID", 
    "getOfferToken", 
    "hasDepotRewards", 
    "isRewardsClaimed", 
    "isSubscribed", 
    "type"
  ], 
  "bases": [
    "gui.platform.products_fetcher.product_descriptor.ProductDescriptor"
  ]
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/subscriptions/subscription_descriptors.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor._onServerSettingsChange

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/subscriptions/subscription_descriptors.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor.expirationTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor"
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor.getOfferID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/subscriptions/subscription_descriptors.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor.getOfferToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/subscriptions/subscription_descriptors.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor.hasDepotRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/subscriptions/subscription_descriptors.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor.isRewardsClaimed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/subscriptions/subscription_descriptors.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor.isSubscribed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor"
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor"
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionProductsFetchController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_SubscriptionProductsFetchController__onWotPlusChanged", 
    "_updateDescriptorsMap", 
    "_wotPlusCtrl", 
    "defaultProductDescriptor", 
    "fini", 
    "init", 
    "platformParams", 
    "productIDToDescriptor"
  ], 
  "bases": [
    "gui.platform.products_fetcher.controller.ProductsFetchController"
  ]
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionProductsFetchController._SubscriptionProductsFetchController__onWotPlusChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionProductsFetchController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/subscriptions/subscriptions_controller.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionProductsFetchController._updateDescriptorsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionProductsFetchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/subscriptions/subscriptions_controller.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionProductsFetchController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionProductsFetchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/subscriptions/subscriptions_controller.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionProductsFetchController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionProductsFetchController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/platform/products_fetcher/subscriptions/subscriptions_controller.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_SUBSCRIPTION_TYPE_TO_TIER", 
    "_WOT_PLUS_COMMON_STATE_TO_UI", 
    "_WOT_PLUS_TIER_TO_UI", 
    "_wotPlusCtrl", 
    "expirationTime", 
    "state", 
    "tier", 
    "tierForUi", 
    "type"
  ], 
  "bases": [
    "gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor"
  ]
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusDescriptor.expirationTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusDescriptor"
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusDescriptor.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusDescriptor"
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusDescriptor.tier

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusDescriptor"
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusDescriptor.tierForUi

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusDescriptor"
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusDescriptor.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusDescriptor"
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusProDescriptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "type"
  ], 
  "bases": [
    "gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor"
  ]
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusProDescriptor.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusProDescriptor"
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusTier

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

### gui.platform.products_fetcher.subscriptions.subscriptions_controller._PlatformProductListParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "additional_data", 
    "category", 
    "country", 
    "language", 
    "product_codes", 
    "response_fields", 
    "response_fields_profile", 
    "setCountry", 
    "setFields", 
    "storefront", 
    "wgid"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller._PlatformProductListParams.setCountry

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller._PlatformProductListParams", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller._PlatformProductListParams.setFields

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.platform.products_fetcher.subscriptions.subscriptions_controller._PlatformProductListParams", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller._logger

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

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.getLanguageCode

- Kind: function
- Signature: (args=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/macroses.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.platform.products_fetcher.subscriptions.subscriptions_controller.wg_await

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "future", 
      "timeout"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 81, 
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

- gui.platform.products_fetcher.subscriptions.subscriptions_controller.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWGNPGeneralRequestController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWGNPGeneralRequestController.getAccountCountry (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWGNPGeneralRequestController — INHERITS → skeletons.gui.platform.wgnp_controllers.IWGNPRequestController (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getState (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getTier (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.IWotPlusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.PlatformSubscriptionsParams — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.PlatformSubscriptionsParams.setCountry (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.PlatformSubscriptionsParams — INHERITS → gui.platform.products_fetcher.controller._PlatformProductListParams (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor._PrimeGamingDescriptor__twitchFilterFunc (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor._onServerSettingsChange (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor.getOfferID (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor.getOfferToken (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor.getPrimeGamingQuest (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor.hasDepotRewards (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor.isRewardsClaimed (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor.expirationTime (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor.isSubscribed (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.PrimeGamingDescriptor — INHERITS → gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController._createDescriptors (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController._requestProducts (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController.getProducts (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController.reset (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController — INHERITS → gui.platform.products_fetcher.controller.FetchController (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.ProductsFetchController — INHERITS → skeletons.gui.platform.product_fetch_controller.IProductFetchController (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.StatusTypes — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor._getEvents (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor._onServerSettingsChange (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor.getOfferID (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor.getOfferToken (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor.hasDepotRewards (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor.isRewardsClaimed (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor.expirationTime (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor.isSubscribed (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor.type (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionDescriptor — INHERITS → gui.platform.products_fetcher.product_descriptor.ProductDescriptor (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionProductsFetchController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionProductsFetchController._SubscriptionProductsFetchController__onWotPlusChanged (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionProductsFetchController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionProductsFetchController._updateDescriptorsMap (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionProductsFetchController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionProductsFetchController.fini (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionProductsFetchController — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionProductsFetchController.init (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.SubscriptionProductsFetchController — INHERITS → gui.platform.products_fetcher.controller.ProductsFetchController (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusDescriptor.expirationTime (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusDescriptor.state (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusDescriptor.tier (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusDescriptor.tierForUi (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusDescriptor.type (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusDescriptor — INHERITS → gui.platform.products_fetcher.subscriptions.subscription_descriptors.SubscriptionDescriptor (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusProDescriptor — DECLARES_PROPERTY → gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusProDescriptor.type (Runtime property descriptor)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusProDescriptor — INHERITS → gui.platform.products_fetcher.subscriptions.subscription_descriptors.WotPlusDescriptor (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller.WotPlusTier — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller._PlatformProductListParams — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller._PlatformProductListParams.setCountry (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller._PlatformProductListParams — DECLARES_METHOD → gui.platform.products_fetcher.subscriptions.subscriptions_controller._PlatformProductListParams.setFields (Runtime class dictionary)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller._PlatformProductListParams — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller — IMPORTS → logging (Runtime module namespace reference)
- gui.platform.products_fetcher.subscriptions.subscriptions_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:26Z | runtime_introspection | Read-only REPL inventory: 97 symbols and 94 relationships.
