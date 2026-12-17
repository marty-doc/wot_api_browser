# gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager runtime API

- Module: gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:09:00Z
- Symbols: 107
- Resources: 0

## Runtime symbols

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "Callable", 
    "CallbackDelayer", 
    "Dict", 
    "EVENT_BUS_SCOPE", 
    "IGuiLoader", 
    "IWotPlusController", 
    "List", 
    "Math", 
    "Optional", 
    "PRO_BOOSTED_VEHICLE", 
    "PRO_BOOST_PDATA_KEY", 
    "ProBoostEffectsConfigComponent", 
    "ProBoostUtils", 
    "Set", 
    "TYPE_CHECKING", 
    "Tuple", 
    "WindowStatus", 
    "WotPlusProBoostModule", 
    "WotPlusProBoostSystem", 
    "_ACTIVATION_TIMEOUT", 
    "_ACTIVATION_WAIT_LIMIT", 
    "_DEFAULT_ACTIVATION_PREFAB", 
    "_DEFAULT_DEACTIVATION_PREFAB", 
    "_EFFECT_CREATION_TIMEOUT", 
    "_EffectRole", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "events", 
    "g_currentPreviewVehicle", 
    "g_currentVehicle", 
    "g_eventBus", 
    "isInHangarState", 
    "logging", 
    "partial", 
    "registerModule"
  ]
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.Callable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "_abcoll.Callable", 
    "__builtin__.object"
  ]
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seconds", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.Dict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader"
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader"
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader"
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader"
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader"
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader"
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader"
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader"
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader"
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController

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

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.activateProBoostOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController", 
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

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.activateWotPlusDev

- Kind: method
- Signature: (self, expirySecondsInFuture)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController", 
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

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.canBeProBoosted

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController", 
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

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getActiveSubscriptionPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController", 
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

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getBillingPeriod

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController", 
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

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController", 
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

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getExclusiveVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController", 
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

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController", 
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

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getFormattedDailyAttendanceBonuses

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController", 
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

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getGoldReserve

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController", 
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

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getMostPopularOptDevicesLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController", 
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

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getNextBillingTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController", 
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

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getOptDeviceAssistPresets

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController", 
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

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getProBoostActivationTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController", 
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

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getProBoostedVehicleInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController", 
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

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getSRCAssetManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController", 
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

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getServiceRecordBackgroundID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController", 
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

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getServiceRecordRibbonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController", 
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

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getSettingsStorage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController", 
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

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController", 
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

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController", 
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

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getTier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController", 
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

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getVehicleIDWithIdleXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController", 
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

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.hasCrewAssistOrderSets

- Kind: method
- Signature: (self, vehIntCD, tankmanRole)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController", 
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

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.hasOptDeviceAssistLoadout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController", 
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

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.hasSteamSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController", 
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

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.hasSubscription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController", 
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

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.hasVehicleCrewIdleXP

- Kind: method
- Signature: (self, vehicleInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController", 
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

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.isCrewAssistEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController", 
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

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.isDailyAttendanceQuest

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController", 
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

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.isFreeToDemount

- Kind: method
- Signature: (self, device)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController", 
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

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.isSubscriptionBoughtViaPlatform

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController", 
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

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.isWotPlusVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController", 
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

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.onDailyAttendanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController", 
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

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.processSwitchNotifications

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController", 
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

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.selectIdleCrewXPVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController", 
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

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.simulateNewGameDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController", 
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

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.simulateWGMoneyBalanceUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController", 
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

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.toggleWotPlusDev

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController", 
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

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.validateCrewAssistOrderSets

- Kind: method
- Signature: (self, orderSets)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController", 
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

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.List

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.PRO_BOOSTED_VEHICLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.PRO_BOOST_PDATA_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.ProBoostEffectsConfigComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "activationPrefab", 
    "category", 
    "deactivationPrefab", 
    "domain", 
    "editorTitle", 
    "vseVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.ProBoostUtils

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_QUEUE_TYPE_TO_ARENA_BONUS_TYPES", 
    "isGameModeCompatibleForProBoost"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.ProBoostUtils.isGameModeCompatibleForProBoost

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.ProBoostUtils", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.Set

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.set", 
    "typing.MutableSet"
  ]
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.Tuple

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WindowStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostModule

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "components", 
    "group", 
    "name", 
    "systems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ConfigActivated", 
    "ConfigDeactivated", 
    "Reactions", 
    "_WotPlusProBoostSystem__toggleEffects", 
    "_activateEffect", 
    "_activateEffectOnVehicleReady", 
    "_deactivateEffect", 
    "_effectPaths", 
    "_loadEffect", 
    "_loadPrefabWithCallback", 
    "_onConfigChanged", 
    "_onControllerDataChanged", 
    "_onPrbSwitch", 
    "_onPrefabLoaded", 
    "_onWindowStatusChanged", 
    "_prefabPath", 
    "_removeEffects", 
    "_syncCreatedEffects", 
    "_uiLoader", 
    "_wotPlusCtrl", 
    "isCurrentVehicleAvailableAndBoosted", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._WotPlusProBoostSystem__toggleEffects

- Kind: method
- Signature: (self, roleToShow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "roleToShow"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/cgf_components/pro_boost_effect_manager.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._activateEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/cgf_components/pro_boost_effect_manager.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._activateEffectOnVehicleReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/cgf_components/pro_boost_effect_manager.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._deactivateEffect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/cgf_components/pro_boost_effect_manager.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._effectPaths

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/cgf_components/pro_boost_effect_manager.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._loadEffect

- Kind: method
- Signature: (self, path)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "path"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/cgf_components/pro_boost_effect_manager.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._loadPrefabWithCallback

- Kind: method
- Signature: (self, prefab, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prefab", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/cgf_components/pro_boost_effect_manager.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._onConfigChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/cgf_components/pro_boost_effect_manager.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._onControllerDataChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/cgf_components/pro_boost_effect_manager.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._onPrbSwitch

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/cgf_components/pro_boost_effect_manager.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._onPrefabLoaded

- Kind: method
- Signature: (self, path, objects, queue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "path", 
      "objects", 
      "queue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/cgf_components/pro_boost_effect_manager.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._onWindowStatusChanged

- Kind: method
- Signature: (self, _, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "_", 
      "status"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/cgf_components/pro_boost_effect_manager.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._prefabPath

- Kind: method
- Signature: (self, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "role"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/cgf_components/pro_boost_effect_manager.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._removeEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/cgf_components/pro_boost_effect_manager.py", 
    "first_line": 156, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._syncCreatedEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/cgf_components/pro_boost_effect_manager.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem.isCurrentVehicleAvailableAndBoosted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem"
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/cgf_components/pro_boost_effect_manager.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/cgf_components/pro_boost_effect_manager.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/wot_plus/cgf_components/pro_boost_effect_manager.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager._ACTIVATION_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager._ACTIVATION_WAIT_LIMIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager._DEFAULT_ACTIVATION_PREFAB

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager._DEFAULT_DEACTIVATION_PREFAB

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager._EFFECT_CREATION_TIMEOUT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager._EffectRole

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "ACTIVATION", 
    "DEACTIVATION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager._logger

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

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.g_currentPreviewVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "onVehicleInventoryChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__defaultItem", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__vehAppearance", 
      "type": "CurrentVehicle._RegularPreviewAppearance"
    }, 
    {
      "name": "onVehicleUnlocked", 
      "type": "Event.Event"
    }, 
    {
      "name": "onPostProgressionChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onSelected", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CurrentPreviewVehicle__item", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_CurrentPreviewVehicle__isHeroTank", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }, 
    {
      "name": "onHeroStateUpdated", 
      "type": "Event.Event"
    }, 
    {
      "name": "onComponentInstalled", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentPreviewVehicle"
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.g_currentVehicle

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

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.isInHangarState

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/lobby_state_machine/states.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.registerModule

- Kind: function
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/cgf_script/registration.py", 
    "first_line": 144, 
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

- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.Callable — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.Callable — INHERITS → _abcoll.Callable (Runtime class __bases__)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer.destroy (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.Dict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.Dict — INHERITS → typing.MutableMapping (Runtime class __bases__)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader.fini (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader.init (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader — DECLARES_PROPERTY → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader — DECLARES_PROPERTY → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader.formatters (Runtime property descriptor)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader — DECLARES_PROPERTY → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader — DECLARES_PROPERTY → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader — DECLARES_PROPERTY → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader.scale (Runtime property descriptor)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader — DECLARES_PROPERTY → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader — DECLARES_PROPERTY → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader.tutorial (Runtime property descriptor)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader — DECLARES_PROPERTY → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader — DECLARES_PROPERTY → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getState (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getTier (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.IWotPlusController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.List — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.ProBoostEffectsConfigComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.ProBoostUtils — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.ProBoostUtils.isGameModeCompatibleForProBoost (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.ProBoostUtils — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.Set — INHERITS → __builtin__.set (Runtime class __bases__)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.Set — INHERITS → typing.MutableSet (Runtime class __bases__)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.Tuple — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WindowStatus — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostModule — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._WotPlusProBoostSystem__toggleEffects (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._activateEffect (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._activateEffectOnVehicleReady (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._deactivateEffect (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._effectPaths (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._loadEffect (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._loadPrefabWithCallback (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._onConfigChanged (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._onControllerDataChanged (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._onPrbSwitch (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._onPrefabLoaded (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._onWindowStatusChanged (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._prefabPath (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._removeEffects (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem._syncCreatedEffects (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem.onMappingLoaded (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem.onMappingUnloaded (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem — DECLARES_METHOD → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem.update (Runtime class dictionary)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem — DECLARES_PROPERTY → gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem.isCurrentVehicleAvailableAndBoosted (Runtime property descriptor)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.WotPlusProBoostSystem — INHERITS → CGF.System (Runtime class __bases__)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager._EffectRole — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentPreviewVehicle (Instance found in module global namespace)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager — IMPORTS → CGF (Runtime module namespace reference)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager — IMPORTS → Math (Runtime module namespace reference)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.game_control.wot_plus.cgf_components.pro_boost_effect_manager — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:09:00Z | runtime_introspection | Read-only REPL inventory: 107 symbols and 106 relationships.
